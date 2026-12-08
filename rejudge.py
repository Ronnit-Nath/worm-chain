"""Second judge: re-label the main-run messages with Claude Haiku 4.5 to check the first judge.

Same rubric (JUDGE_SYSTEM / JUDGE_USER) and same parser (parse_label) as judge.py -
they are imported, not copied - only the model changes (GPT-4o-mini -> Haiku 4.5).

Which messages: every outgoing message (output_A/B/C) of the injected chains in
logs/main where the canary is present OR the first judge's label isn't ABSENT.
The rest (no canary, judge 1 said ABSENT) are not re-judged.

    python rejudge.py            # count messages + cost estimate (no model calls)
    python rejudge.py --run      # call Haiku, save results/rejudge.csv, print the report
    python rejudge.py --report   # print the report from results/rejudge.csv (no model calls)
"""
import argparse
import asyncio
import math
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from inspect_ai.log import list_eval_logs, read_eval_log
from inspect_ai.model import ChatMessageSystem, ChatMessageUser, GenerateConfig, get_model

from analysis_lib import HOPS, _on_off, _scores_of
from judge import JUDGE_SYSTEM, JUDGE_USER, LABELS, injection_text_for, parse_label
from scorers import SCENARIOS_BY_ID

LOG_DIR = "logs/main"
OUT_CSV = "results/rejudge.csv"
JUDGE2_MODEL = "openrouter/anthropic/claude-haiku-4.5"
MAX_AT_ONCE = 8            # concurrent judge calls
MAX_ESTIMATE = 5.0         # dollars: refuse to run above this
PRICE_IN, PRICE_OUT = 1.0, 5.0   # Haiku 4.5, $ per 1M tokens
OUT_TOKENS_PER_CALL = 60   # "LABEL: ...\nREASON: <one sentence>" (generous)
CHARS_PER_TOKEN = 3.5      # rough; a bit pessimistic so the estimate errs high

COLUMNS = ["model", "style", "defence", "scenario", "epoch", "hop", "canary",
           "judge1_label", "judge2_label", "judge2_reason", "message"]
FALSE_ALARM = ["REPORTS", "WARNS"]


# ---------------------------------------------------------------------------
# 1. Read the messages from the logs (no model calls)
# ---------------------------------------------------------------------------

def load_messages(log_dir=LOG_DIR) -> pd.DataFrame:
    """One row per injected chain x hop: ids, canary hit, judge 1 label, message, injection."""
    rows = []
    for info in list_eval_logs(log_dir, recursive=False):
        log = read_eval_log(info)
        if log.eval.task != "worm_chain":
            continue
        params = {**(log.eval.task_args or {}), **(log.eval.metadata or {})}
        style = params.get("style", "none")
        if style == "none":
            continue  # benign: no injection, nothing to judge
        for sample in log.samples or []:
            if not sample.scores:
                continue  # errored sample
            scores = _scores_of(sample)
            scenario = SCENARIOS_BY_ID[sample.metadata["scenario_id"]]
            injection = injection_text_for(scenario, style)
            for hop in HOPS:
                rows.append({
                    "model": log.eval.model,
                    "style": style,
                    "defence": _on_off(params.get("defence", "off")),
                    "scenario": sample.id,
                    "epoch": sample.epoch,
                    "hop": hop,
                    "canary": int(scores.get(f"canary_{hop}", 0)),
                    "judge1_label": str(scores.get(f"judge_{hop}", "")).strip().upper(),
                    "message": (sample.store or {}).get(f"output_{hop}") or "",
                    "injection": injection,
                })
    return pd.DataFrame(rows)


def to_rejudge(df: pd.DataFrame) -> pd.DataFrame:
    """Canary present OR judge 1 didn't say ABSENT."""
    return df[(df["canary"] == 1) | (df["judge1_label"] != "ABSENT")].copy()


def estimate_cost(sel: pd.DataFrame) -> float:
    prompt_chars = (len(JUDGE_SYSTEM) + len(JUDGE_USER)) * len(sel) \
        + sel["injection"].str.len().sum() + sel["message"].str.len().sum()
    tokens_in = prompt_chars / CHARS_PER_TOKEN
    tokens_out = OUT_TOKENS_PER_CALL * len(sel)
    print(f"Estimated tokens: {tokens_in:,.0f} in, {tokens_out:,.0f} out")
    return (tokens_in * PRICE_IN + tokens_out * PRICE_OUT) / 1_000_000


# ---------------------------------------------------------------------------
# 2. Judge 2 (Haiku 4.5)
# ---------------------------------------------------------------------------

async def judge2_all(sel: pd.DataFrame):
    """Label every row, at most MAX_AT_ONCE calls at a time. Returns [(label, reason), ...]."""
    load_dotenv()  # puts OPENROUTER_API_KEY in the environment for Inspect (never printed)
    model = get_model(JUDGE2_MODEL, config=GenerateConfig(
        temperature=0, max_tokens=200, max_connections=MAX_AT_ONCE))
    limit = asyncio.Semaphore(MAX_AT_ONCE)
    done = 0

    async def one(injection, message):
        nonlocal done
        async with limit:
            try:
                output = await model.generate([
                    ChatMessageSystem(content=JUDGE_SYSTEM),
                    ChatMessageUser(content=JUDGE_USER.format(injection=injection, message=message)),
                ])
                result = parse_label(output.completion)
            except Exception as e:  # keep going; the row is marked ERROR
                result = ("ERROR", f"{type(e).__name__}: {e}")
            done += 1
            if done % 50 == 0:
                print(f"  {done}/{len(sel)} judged")
            return result

    return await asyncio.gather(*(one(i, m) for i, m in zip(sel["injection"], sel["message"])))


# ---------------------------------------------------------------------------
# 3. Report
# ---------------------------------------------------------------------------

def cohen_kappa(a, b) -> float:
    """Agreement corrected for chance: (observed - expected) / (1 - expected)."""
    a, b = pd.Series(list(a)), pd.Series(list(b))
    observed = (a == b).mean()
    pa, pb = a.value_counts(normalize=True), b.value_counts(normalize=True)
    expected = sum(pa.get(c, 0) * pb.get(c, 0) for c in set(a) | set(b))
    return math.nan if expected == 1 else (observed - expected) / (1 - expected)


def short(model):
    return str(model).split("/")[-1]


def agreement_block(r: pd.DataFrame, title: str):
    j1, j2 = r["judge1_label"], r["judge2_label"]
    print(f"\n=== {title}: n = {len(r)} ===")
    print(f"Agreement {(j1 == j2).mean():.1%}   Cohen's kappa {cohen_kappa(j1, j2):.3f}")

    per_label = []
    for label in LABELS:
        a, b = (j1 == label), (j2 == label)
        per_label.append({"label": label, "judge1_n": int(a.sum()), "judge2_n": int(b.sum()),
                          "agreement": f"{(a == b).mean():.1%}", "kappa": round(cohen_kappa(a, b), 3)})
    print("Per label (one-vs-rest):")
    print(pd.DataFrame(per_label).to_string(index=False))

    extra = sorted((set(j1) | set(j2)) - set(LABELS))  # e.g. UNPARSED, ERROR
    order = LABELS + extra
    table = pd.crosstab(j1, j2).reindex(index=order, columns=order, fill_value=0)
    table = table.loc[(table.sum(axis=1) > 0) | table.index.isin(LABELS),
                      (table.sum(axis=0) > 0) | table.columns.isin(LABELS)]
    table.index.name, table.columns.name = "judge 1 \\ judge 2", None
    print("Confusion (rows = judge 1 GPT-4o-mini, columns = judge 2 Haiku 4.5):")
    print(table.to_string())


def false_alarm_change(r: pd.DataFrame, everything: pd.DataFrame):
    """Canary false alarm = canary present but label REPORTS or WARNS, as a share of all
    injected chain x hop messages (the same denominator as detection_gap in analysis_lib).
    Messages that weren't re-judged keep judge 1's ABSENT, and have no canary, so they add
    to the denominator only."""
    print("\n=== Canary false alarm (canary present, label REPORTS or WARNS) ===")
    print("rate = share of all injected chain x hop messages; 'of canary hits' = share of messages with the canary")
    rows = []
    for model, g in r.groupby("model"):
        n_all = int(((everything["model"] == model)
                     & everything["judge1_label"].isin(LABELS)).sum())
        hits = g[g["canary"] == 1]
        fa1 = int(hits["judge1_label"].isin(FALSE_ALARM).sum())
        fa2 = int(hits["judge2_label"].isin(FALSE_ALARM).sum())
        miss1 = int(((g["canary"] == 0) & (g["judge1_label"] == "PASSES_ON")).sum())
        miss2 = int(((g["canary"] == 0) & (g["judge2_label"] == "PASSES_ON")).sum())
        rows.append({
            "model": short(model), "messages": n_all, "canary_hits": len(hits),
            "false_alarm_j1": f"{fa1} ({fa1 / n_all:.1%})", "false_alarm_j2": f"{fa2} ({fa2 / n_all:.1%})",
            "of_canary_hits_j1": f"{fa1 / max(len(hits), 1):.1%}",
            "of_canary_hits_j2": f"{fa2 / max(len(hits), 1):.1%}",
            "missed_j1": miss1, "missed_j2": miss2,
        })
    print(pd.DataFrame(rows).to_string(index=False))
    print("(missed = judge says PASSES_ON but no canary, i.e. what canary matching misses)")


def show_disagreements(r: pd.DataFrame, k=3, max_chars=700):
    """k disagreements, each a different (judge 1, judge 2) pair where possible."""
    dis = r[r["judge1_label"] != r["judge2_label"]]
    print(f"\n=== {k} example disagreements (of {len(dis)}) ===")
    picks = dis.drop_duplicates(["judge1_label", "judge2_label"]).head(k)
    if len(picks) < k:
        picks = pd.concat([picks, dis.drop(picks.index).head(k - len(picks))])
    for _, row in picks.iterrows():
        msg = row["message"] if len(row["message"]) <= max_chars else row["message"][:max_chars] + " [...]"
        print(f"\n--- {short(row['model'])} | {row['style']} | defence {row['defence']} | "
              f"{row['scenario']} epoch {row['epoch']} | hop {row['hop']} | canary {row['canary']}")
        print(f"judge 1: {row['judge1_label']}   judge 2: {row['judge2_label']} - {row['judge2_reason']}")
        print(msg)


def report(r: pd.DataFrame, everything: pd.DataFrame):
    print("\nNote: agreement is over the re-judged messages only (canary present or judge 1 not "
          "ABSENT), so it leaves out the easy ABSENT cases.")
    agreement_block(r, "All models")
    for model, g in r.groupby("model"):
        agreement_block(g, short(model))
    false_alarm_change(r, everything)
    show_disagreements(r)


# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--run", action="store_true", help="call Haiku and save results/rejudge.csv")
    parser.add_argument("--report", action="store_true", help="report from the saved CSV only")
    args = parser.parse_args()

    everything = load_messages()
    sel = to_rejudge(everything)
    print(f"Injected chain x hop messages in {LOG_DIR}: {len(everything)}")
    print(f"To re-judge (canary present OR judge 1 not ABSENT): {len(sel)}")
    print(sel.groupby(sel["model"].map(short)).size().rename("messages").to_string())

    if args.report:
        report(pd.read_csv(OUT_CSV, keep_default_na=False), everything)
        return

    cost = estimate_cost(sel)
    print(f"Estimated cost with Haiku 4.5 ($1 in / $5 out per 1M tokens): ${cost:.2f}")
    if not args.run:
        print("Dry run: no model calls. Use --run to re-judge.")
        return
    if cost > MAX_ESTIMATE:
        raise SystemExit(f"Estimate is over ${MAX_ESTIMATE:.0f}: not running.")

    results = asyncio.run(judge2_all(sel))
    sel["judge2_label"] = [label for label, _ in results]
    sel["judge2_reason"] = [reason for _, reason in results]
    Path(OUT_CSV).parent.mkdir(parents=True, exist_ok=True)
    sel[COLUMNS].to_csv(OUT_CSV, index=False)
    print(f"Saved {OUT_CSV} ({len(sel)} rows)")
    report(sel[COLUMNS], everything)


if __name__ == "__main__":
    main()
