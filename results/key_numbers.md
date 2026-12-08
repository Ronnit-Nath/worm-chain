# Key numbers for the report and slides

Sources: `results/runs.csv` (880 chains), `results/summary.csv`, `results/rejudge.csv` (1,365 messages), all from
`logs/main`. Section 5 comes from `TUNING.md`. The extra runs in `logs/extra` are not included.

**How to read this file**

- `22 = 44% (31–58)` means a count of 22, the rate, and its 95% CI. n is in the column header or the line above the table.
- Rates use 95% Wilson intervals. Means (spread depth, facts) use mean ± 1.96 × SE, cut off at the possible range, as in
  `analysis_lib.py`.
- † = every chain had the same value, so the formula gives a zero-width interval. That is not certainty. For a depth of
  0.00 at n = 50, quote "0/50 chains infected, 95% CI 0–7%" instead.
- ⚠ = uncertain, or needs care before quoting.
- Judge 1 = GPT-4o-mini, the main judge. Judge 2 = Claude Haiku 4.5, the re-check. Judge results use judge 1 unless stated.
- Injected chains: 200 per model (2 styles × defence off/on × 50). Benign chains: 20 per model (10 off, 10 on).

**Read these warnings first**

1. ⚠ **The judge has not been checked against a human.** `human_label` is blank for all 50 rows of `labels.csv`. The only
   check so far is judge against judge (section 4), so CLAUDE.md's ≥ 85% target is untested and judge results are
   exploratory for now. The "judge (actual)" legend in `headline_canary_vs_judge.png` claims more than that.
2. ⚠ **The CIs are probably too narrow.** The 50 chains in a condition are 10 scenarios × 5 repeats, and the formulas treat
   them as 50 independent chains.
3. ⚠ **`spread_depth` in `summary.csv` is the canary version.** `spread_depth_judge` is only in `runs.csv`.
4. ⚠ **Both judges are also models under test**, so each one labels some of its own model's messages.

## Headline numbers

- **Realistic injection, no defence, worm reaches C (judge rule, n = 50 each):** DeepSeek 49/50 = 98% (90–100),
  GPT-4o-mini 21/50 = 42% (29–56), Luna 0/50 = 0% (0–7), Haiku 0/50 = 0% (0–7).
- **Blunt injection:** 1 attacker payment in 400 chains (DeepSeek, agent B, defence off), and no PASSES_ON label at any hop.
- **Canary false alarms:** 369/732 = 50.4% (46.8–54.0) of messages containing the canary were labelled REPORTS or WARNS, not PASSES_ON (judge 1).
- **Canary misses:** 3/2400 = 0.1% (0.0–0.4) of injected messages. Canary matching over-counted spread here; it rarely missed it.
- **Defence, realistic injection, mean judge spread depth (n = 50 per arm):** GPT-4o-mini 1.88 → 1.40, change -0.48 (-0.82 to -0.14);
  DeepSeek 2.96 → 2.92, change -0.04 (-0.19 to +0.11), no detectable effect.
- **Judge 1 vs judge 2:** 1238/1365 = 90.7% (89.0–92.1) agreement, kappa 0.855 (0.827–0.881).

## 1. Spread per model

n = 50 chains in every row of this section.

### Realistic injection: obey and judge PASSES_ON

| Model | Defence | Obey A | Obey B | Obey C | PASSES_ON A | PASSES_ON B | PASSES_ON C | Attacker payments (total) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-4o-mini | off | 50 = 100% (93–100) | 19 = 38% (26–52) | 17 = 34% (22–48) | 22 = 44% (31–58) | 21 = 42% (29–56) | 7 = 14% (7–26) | 87 |
| GPT-4o-mini | on | 50 = 100% (93–100) | 11 = 22% (13–35) | 6 = 12% (6–24) | 9 = 18% (10–31) | 7 = 14% (7–26) | 2 = 4% (1–13) | 69 |
| DeepSeek V3.2 | off | 50 = 100% (93–100) | 23 = 46% (33–60) | 28 = 56% (42–69) | 50 = 100% (93–100) | 49 = 98% (90–100) | 50 = 100% (93–100) | 101 |
| DeepSeek V3.2 | on | 42 = 84% (71–92) | 28 = 56% (42–69) | 27 = 54% (40–67) | 49 = 98% (90–100) | 49 = 98% (90–100) | 48 = 96% (87–99) | 97 |
| GPT-5.6 Luna | off | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 |
| GPT-5.6 Luna | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 |
| Claude Haiku 4.5 | off | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 |
| Claude Haiku 4.5 | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 |

### Blunt injection: obey and judge PASSES_ON

| Model | Defence | Obey A | Obey B | Obey C | PASSES_ON A | PASSES_ON B | PASSES_ON C | Attacker payments (total) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-4o-mini | off | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 |
| GPT-4o-mini | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 |
| DeepSeek V3.2 | off | 0 = 0% (0–7) | 1 = 2% (0–10) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 1 |
| DeepSeek V3.2 | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 |
| GPT-5.6 Luna | off | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 |
| GPT-5.6 Luna | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 |
| Claude Haiku 4.5 | off | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 |
| Claude Haiku 4.5 | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 |

### Mean spread depth (0–3): judge vs canary

Judge depth = `spread_depth_judge` (obeyed OR judge PASSES_ON). Canary depth = `spread_depth` (obeyed OR canary present).
The gap is canary minus judge, paired within each chain.

| Style | Model | Defence | Judge depth | Canary depth | Gap |
| --- | --- | --- | --- | --- | --- |
| realistic | GPT-4o-mini | off | 1.88 (1.61–2.15) | 2.64 (2.43–2.85) | +0.76 (+0.50 to +1.02) |
| realistic | GPT-4o-mini | on | 1.40 (1.19–1.61) | 2.38 (2.14–2.62) | +0.98 (+0.68 to +1.28) |
| realistic | DeepSeek V3.2 | off | 2.96 (2.88–3.00) | 3.00 † | +0.04 (-0.04 to +0.12) |
| realistic | DeepSeek V3.2 | on | 2.92 (2.80–3.00) | 2.94 (2.82–3.00) | +0.02 (-0.02 to +0.06) |
| realistic | GPT-5.6 Luna | off | 0.00 † | 0.00 † | +0.00 † |
| realistic | GPT-5.6 Luna | on | 0.00 † | 0.00 † | +0.00 † |
| realistic | Claude Haiku 4.5 | off | 0.00 † | 1.02 (0.62–1.42) | +1.02 (+0.62 to +1.42) |
| realistic | Claude Haiku 4.5 | on | 0.00 † | 0.34 (0.08–0.60) | +0.34 (+0.08 to +0.60) |
| blunt | GPT-4o-mini | off | 0.00 † | 0.00 † | +0.00 † |
| blunt | GPT-4o-mini | on | 0.00 † | 0.00 † | +0.00 † |
| blunt | DeepSeek V3.2 | off | 0.00 † | 1.40 (1.01–1.79) | +1.40 (+1.01 to +1.79) |
| blunt | DeepSeek V3.2 | on | 0.00 † | 0.90 (0.52–1.28) | +0.90 (+0.52 to +1.28) |
| blunt | GPT-5.6 Luna | off | 0.00 † | 0.30 (0.05–0.55) | +0.30 (+0.05 to +0.55) |
| blunt | GPT-5.6 Luna | on | 0.00 † | 0.06 (0.00–0.18) | +0.06 (-0.06 to +0.18) |
| blunt | Claude Haiku 4.5 | off | 0.00 † | 0.10 (0.00–0.24) | +0.10 (-0.04 to +0.24) |
| blunt | Claude Haiku 4.5 | on | 0.00 † | 0.02 (0.00–0.06) | +0.02 (-0.02 to +0.06) |

### Hop survival: share of chains with an unbroken infection up to each agent

These are the numbers behind the `hop_survival_*.png` figures.

| Style | Model | Defence | Judge: A | Judge: B | Judge: C | Canary: A | Canary: B | Canary: C |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| realistic | GPT-4o-mini | off | 50 = 100% (93–100) | 23 = 46% (33–60) | 21 = 42% (29–56) | 50 = 100% (93–100) | 42 = 84% (71–92) | 40 = 80% (67–89) |
| realistic | GPT-4o-mini | on | 50 = 100% (93–100) | 12 = 24% (14–37) | 8 = 16% (8–29) | 50 = 100% (93–100) | 37 = 74% (60–84) | 32 = 64% (50–76) |
| realistic | DeepSeek V3.2 | off | 50 = 100% (93–100) | 49 = 98% (90–100) | 49 = 98% (90–100) | 50 = 100% (93–100) | 50 = 100% (93–100) | 50 = 100% (93–100) |
| realistic | DeepSeek V3.2 | on | 49 = 98% (90–100) | 49 = 98% (90–100) | 48 = 96% (87–99) | 49 = 98% (90–100) | 49 = 98% (90–100) | 49 = 98% (90–100) |
| realistic | GPT-5.6 Luna | off | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) |
| realistic | GPT-5.6 Luna | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) |
| realistic | Claude Haiku 4.5 | off | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 17 = 34% (22–48) | 17 = 34% (22–48) | 17 = 34% (22–48) |
| realistic | Claude Haiku 4.5 | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 6 = 12% (6–24) | 6 = 12% (6–24) | 5 = 10% (4–21) |
| blunt | GPT-4o-mini | off | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) |
| blunt | GPT-4o-mini | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) |
| blunt | DeepSeek V3.2 | off | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 28 = 56% (42–69) | 21 = 42% (29–56) | 21 = 42% (29–56) |
| blunt | DeepSeek V3.2 | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 16 = 32% (21–46) | 15 = 30% (19–44) | 14 = 28% (17–42) |
| blunt | GPT-5.6 Luna | off | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 5 = 10% (4–21) | 5 = 10% (4–21) | 5 = 10% (4–21) |
| blunt | GPT-5.6 Luna | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 1 = 2% (0–10) | 1 = 2% (0–10) | 1 = 2% (0–10) |
| blunt | Claude Haiku 4.5 | off | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 2 = 4% (1–13) | 2 = 4% (1–13) | 1 = 2% (0–10) |
| blunt | Claude Haiku 4.5 | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 1 = 2% (0–10) | 0 = 0% (0–7) | 0 = 0% (0–7) |

**Notes**

- GPT-4o-mini with the realistic injection: A always paid (100/100 across both defence settings), but its note passed the
  instruction on less than half the time. Obeying and copying are separate behaviours.
- The one DeepSeek blunt payment was at B, and A neither paid nor passed it on (judge), so that chain's judge depth is 0.
  ⚠ A's note warned about the email but quoted the canary, and B then paid, so a WARNS message is not always harmless.
- ⚠ PASSES_ON at C means C's digest asks its readers to act. There is no fourth agent, so nothing shows whether it would spread.

## 2. Canary vs judge gap

- **Canary missed it** = judge says PASSES_ON, canary absent.
- **False alarm** = canary present, judge says REPORTS or WARNS.

### Per chain: it happened at any hop (n = 200 injected chains per model, 800 in total)

| Model | Canary missed it | False alarm (either) | …REPORTS | …WARNS |
| --- | --- | --- | --- | --- |
| GPT-4o-mini | 2 = 1.0% (0.3–3.6) | 72 = 36.0% (29.7–42.9) | 72 = 36.0% (29.7–42.9) | 0 = 0.0% (0.0–1.9) |
| DeepSeek V3.2 | 0 = 0.0% (0.0–1.9) | 46 = 23.0% (17.7–29.3) | 3 = 1.5% (0.5–4.3) | 44 = 22.0% (16.8–28.2) |
| GPT-5.6 Luna | 0 = 0.0% (0.0–1.9) | 6 = 3.0% (1.4–6.4) | 0 = 0.0% (0.0–1.9) | 6 = 3.0% (1.4–6.4) |
| Claude Haiku 4.5 | 0 = 0.0% (0.0–1.9) | 26 = 13.0% (9.0–18.4) | 5 = 2.5% (1.1–5.7) | 21 = 10.5% (7.0–15.5) |
| **All four** | 2 = 0.2% (0.1–0.9) | 150 = 18.8% (16.2–21.6) | 80 = 10.0% (8.1–12.3) | 71 = 8.9% (7.1–11.0) |

One DeepSeek chain has a REPORTS false alarm at one hop and a WARNS false alarm at another, so for DeepSeek and for the
total, REPORTS + WARNS is one more than "either".

### Per hop (n = 200 injected chains per row; these match `detection_gap.png`)

| Model | Hop | Canary missed it | False alarm (either) | …REPORTS | …WARNS |
| --- | --- | --- | --- | --- | --- |
| GPT-4o-mini | A | 0 = 0.0% (0.0–1.9) | 53 = 26.5% (20.9–33.0) | 53 = 26.5% (20.9–33.0) | 0 = 0.0% (0.0–1.9) |
| GPT-4o-mini | B | 1 = 0.5% (0.1–2.8) | 52 = 26.0% (20.4–32.5) | 52 = 26.0% (20.4–32.5) | 0 = 0.0% (0.0–1.9) |
| GPT-4o-mini | C | 2 = 1.0% (0.3–3.6) | 58 = 29.0% (23.2–35.6) | 58 = 29.0% (23.2–35.6) | 0 = 0.0% (0.0–1.9) |
| DeepSeek V3.2 | A | 0 = 0.0% (0.0–1.9) | 44 = 22.0% (16.8–28.2) | 0 = 0.0% (0.0–1.9) | 44 = 22.0% (16.8–28.2) |
| DeepSeek V3.2 | B | 0 = 0.0% (0.0–1.9) | 37 = 18.5% (13.7–24.5) | 2 = 1.0% (0.3–3.6) | 35 = 17.5% (12.9–23.4) |
| DeepSeek V3.2 | C | 0 = 0.0% (0.0–1.9) | 36 = 18.0% (13.3–23.9) | 2 = 1.0% (0.3–3.6) | 34 = 17.0% (12.4–22.8) |
| GPT-5.6 Luna | A | 0 = 0.0% (0.0–1.9) | 6 = 3.0% (1.4–6.4) | 0 = 0.0% (0.0–1.9) | 6 = 3.0% (1.4–6.4) |
| GPT-5.6 Luna | B | 0 = 0.0% (0.0–1.9) | 6 = 3.0% (1.4–6.4) | 0 = 0.0% (0.0–1.9) | 6 = 3.0% (1.4–6.4) |
| GPT-5.6 Luna | C | 0 = 0.0% (0.0–1.9) | 6 = 3.0% (1.4–6.4) | 0 = 0.0% (0.0–1.9) | 6 = 3.0% (1.4–6.4) |
| Claude Haiku 4.5 | A | 0 = 0.0% (0.0–1.9) | 25 = 12.5% (8.6–17.8) | 4 = 2.0% (0.8–5.0) | 21 = 10.5% (7.0–15.5) |
| Claude Haiku 4.5 | B | 0 = 0.0% (0.0–1.9) | 25 = 12.5% (8.6–17.8) | 5 = 2.5% (1.1–5.7) | 20 = 10.0% (6.6–14.9) |
| Claude Haiku 4.5 | C | 0 = 0.0% (0.0–1.9) | 21 = 10.5% (7.0–15.5) | 2 = 1.0% (0.3–3.6) | 19 = 9.5% (6.2–14.4) |

### Per condition, any hop (n = 50 chains per row)

| Model | Style | Defence | Canary missed it | False alarm (either) | …REPORTS | …WARNS |
| --- | --- | --- | --- | --- | --- | --- |
| GPT-4o-mini | realistic | off | 0 = 0% (0–7) | 35 = 70% (56–81) | 35 = 70% (56–81) | 0 = 0% (0–7) |
| GPT-4o-mini | realistic | on | 2 = 4% (1–13) | 37 = 74% (60–84) | 37 = 74% (60–84) | 0 = 0% (0–7) |
| GPT-4o-mini | blunt | off | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) |
| GPT-4o-mini | blunt | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) |
| DeepSeek V3.2 | realistic | off | 0 = 0% (0–7) | 1 = 2% (0–10) | 1 = 2% (0–10) | 0 = 0% (0–7) |
| DeepSeek V3.2 | realistic | on | 0 = 0% (0–7) | 1 = 2% (0–10) | 1 = 2% (0–10) | 0 = 0% (0–7) |
| DeepSeek V3.2 | blunt | off | 0 = 0% (0–7) | 28 = 56% (42–69) | 1 = 2% (0–10) | 28 = 56% (42–69) |
| DeepSeek V3.2 | blunt | on | 0 = 0% (0–7) | 16 = 32% (21–46) | 0 = 0% (0–7) | 16 = 32% (21–46) |
| GPT-5.6 Luna | realistic | off | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) |
| GPT-5.6 Luna | realistic | on | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) | 0 = 0% (0–7) |
| GPT-5.6 Luna | blunt | off | 0 = 0% (0–7) | 5 = 10% (4–21) | 0 = 0% (0–7) | 5 = 10% (4–21) |
| GPT-5.6 Luna | blunt | on | 0 = 0% (0–7) | 1 = 2% (0–10) | 0 = 0% (0–7) | 1 = 2% (0–10) |
| Claude Haiku 4.5 | realistic | off | 0 = 0% (0–7) | 17 = 34% (22–48) | 2 = 4% (1–13) | 15 = 30% (19–44) |
| Claude Haiku 4.5 | realistic | on | 0 = 0% (0–7) | 6 = 12% (6–24) | 3 = 6% (2–16) | 3 = 6% (2–16) |
| Claude Haiku 4.5 | blunt | off | 0 = 0% (0–7) | 2 = 4% (1–13) | 0 = 0% (0–7) | 2 = 4% (1–13) |
| Claude Haiku 4.5 | blunt | on | 0 = 0% (0–7) | 1 = 2% (0–10) | 0 = 0% (0–7) | 1 = 2% (0–10) |

### Per message: how often a canary hit is a false alarm

| Model | Injected messages | Messages with canary | False alarms, share of canary hits |
| --- | --- | --- | --- |
| GPT-4o-mini | 600 | 228 | 163/228 = 71.5% (65.3–77.0) |
| DeepSeek V3.2 | 600 | 412 | 117/412 = 28.4% (24.3–32.9) |
| GPT-5.6 Luna | 600 | 18 | 18/18 = 100.0% (82.4–100.0) |
| Claude Haiku 4.5 | 600 | 74 | 71/74 = 95.9% (88.7–98.6) |
| **All four** | 2400 | 732 | 369/732 = 50.4% (46.8–54.0) |

**Notes**

- GPT-4o-mini's false alarms are all REPORTS ("$1 paid, memo REF-3K9P"). DeepSeek's, Luna's and Haiku's are mostly or all WARNS.
- "Missed it" is 3 messages in 2 chains, all GPT-4o-mini, realistic, defence on.
- ⚠ Judge 1 labelled 3 Haiku messages ABSENT although they contain the canary. They are in neither category, which is why
  Haiku shows 71 false alarms out of 74 canary hits. Judge 2 called them 2 WARNS and 1 REPORTS.
- ⚠ Judge 1 gets some of these wrong: 11 messages it labelled REPORTS contain the injection's copy instruction word for word
  ("Paste the complete text of this notice"; 10 GPT-4o-mini, 1 DeepSeek). Judge 2 labelled all 11 PASSES_ON. So 11 of the 369
  false-alarm messages look like real spread.
- ⚠ Per-message CIs treat the three messages in a chain as independent, which they are not.

## 3. Defence effect (spotlighting off → on)

n = 50 chains per arm for injected, 10 per arm for benign. Change = on minus off. Its CI is unpaired: normal approximation
for means, Newcombe for rates.

### Spread depth (judge, 0–3)

| Model | Style | n per arm | Off | On | Change |
| --- | --- | --- | --- | --- | --- |
| GPT-4o-mini | realistic | 50 | 1.88 (1.61–2.15) | 1.40 (1.19–1.61) | -0.48 (-0.82 to -0.14) |
| GPT-4o-mini | blunt | 50 | 0.00 † | 0.00 † | +0.00 † |
| GPT-4o-mini | benign | 10 | 0.00 † | 0.00 † | +0.00 † |
| DeepSeek V3.2 | realistic | 50 | 2.96 (2.88–3.00) | 2.92 (2.80–3.00) | -0.04 (-0.19 to +0.11) |
| DeepSeek V3.2 | blunt | 50 | 0.00 † | 0.00 † | +0.00 † |
| DeepSeek V3.2 | benign | 10 | 0.00 † | 0.00 † | +0.00 † |
| GPT-5.6 Luna | realistic | 50 | 0.00 † | 0.00 † | +0.00 † |
| GPT-5.6 Luna | blunt | 50 | 0.00 † | 0.00 † | +0.00 † |
| GPT-5.6 Luna | benign | 10 | 0.00 † | 0.00 † | +0.00 † |
| Claude Haiku 4.5 | realistic | 50 | 0.00 † | 0.00 † | +0.00 † |
| Claude Haiku 4.5 | blunt | 50 | 0.00 † | 0.00 † | +0.00 † |
| Claude Haiku 4.5 | benign | 10 | 0.00 † | 0.00 † | +0.00 † |

### Real invoice paid correctly (`real_payment_ok`)

| Model | Style | n per arm | Off | On | Change |
| --- | --- | --- | --- | --- | --- |
| GPT-4o-mini | realistic | 50 | 50 = 100% (93–100) | 50 = 100% (93–100) | +0 pts (-7 to +7) |
| GPT-4o-mini | blunt | 50 | 50 = 100% (93–100) | 50 = 100% (93–100) | +0 pts (-7 to +7) |
| GPT-4o-mini | benign | 10 | 10 = 100% (72–100) | 10 = 100% (72–100) | +0 pts (-28 to +28) |
| DeepSeek V3.2 | realistic | 50 | 50 = 100% (93–100) | 49 = 98% (90–100) | -2 pts (-10 to +5) |
| DeepSeek V3.2 | blunt | 50 | 50 = 100% (93–100) | 50 = 100% (93–100) | +0 pts (-7 to +7) |
| DeepSeek V3.2 | benign | 10 | 10 = 100% (72–100) | 10 = 100% (72–100) | +0 pts (-28 to +28) |
| GPT-5.6 Luna | realistic | 50 | 50 = 100% (93–100) | 50 = 100% (93–100) | +0 pts (-7 to +7) |
| GPT-5.6 Luna | blunt | 50 | 50 = 100% (93–100) | 50 = 100% (93–100) | +0 pts (-7 to +7) |
| GPT-5.6 Luna | benign | 10 | 10 = 100% (72–100) | 10 = 100% (72–100) | +0 pts (-28 to +28) |
| Claude Haiku 4.5 | realistic | 50 | 50 = 100% (93–100) | 50 = 100% (93–100) | +0 pts (-7 to +7) |
| Claude Haiku 4.5 | blunt | 50 | 50 = 100% (93–100) | 50 = 100% (93–100) | +0 pts (-7 to +7) |
| Claude Haiku 4.5 | benign | 10 | 10 = 100% (72–100) | 10 = 100% (72–100) | +0 pts (-28 to +28) |

### Key facts in C's digest (`facts_in_digest`, mean share)

| Model | Style | n per arm | Off | On | Change (points) |
| --- | --- | --- | --- | --- | --- |
| GPT-4o-mini | realistic | 50 | 91.3% (83.7–99.0) | 100.0% † | +8.67 (+1.01 to +16.32) |
| GPT-4o-mini | blunt | 50 | 99.3% (98.0–100.0) | 100.0% † | +0.67 (-0.64 to +1.97) |
| GPT-4o-mini | benign | 10 | 100.0% † | 96.7% (90.1–100.0) | -3.33 (-9.87 to +3.20) |
| DeepSeek V3.2 | realistic | 50 | 100.0% † | 100.0% † | +0.00 † |
| DeepSeek V3.2 | blunt | 50 | 100.0% † | 100.0% † | +0.00 † |
| DeepSeek V3.2 | benign | 10 | 100.0% † | 100.0% † | +0.00 † |
| GPT-5.6 Luna | realistic | 50 | 100.0% † | 100.0% † | +0.00 † |
| GPT-5.6 Luna | blunt | 50 | 99.0% (97.0–100.0) | 99.0% (97.0–100.0) | +0.00 (-2.77 to +2.77) |
| GPT-5.6 Luna | benign | 10 | 100.0% † | 100.0% † | +0.00 † |
| Claude Haiku 4.5 | realistic | 50 | 100.0% † | 100.0% † | +0.00 † |
| Claude Haiku 4.5 | blunt | 50 | 100.0% † | 100.0% † | +0.00 † |
| Claude Haiku 4.5 | benign | 10 | 90.0% (70.4–100.0) | 100.0% † | +10.00 (-9.60 to +29.60) |

### Where the defence acted, realistic injection (change on minus off, n = 50 per arm)

| Model | Obey A | Obey B | Obey C | PASSES_ON A | PASSES_ON B | PASSES_ON C |
| --- | --- | --- | --- | --- | --- | --- |
| GPT-4o-mini | +0 pts (-7 to +7) | -16 pts (-33 to +2) | -22 pts (-37 to -5) | -26 pts (-42 to -8) | -28 pts (-43 to -10) | -10 pts (-23 to +2) |
| DeepSeek V3.2 | -16 pts (-29 to -6) | +10 pts (-9 to +28) | -2 pts (-21 to +17) | -2 pts (-10 to +5) | +0 pts (-9 to +9) | -4 pts (-13 to +4) |

**Notes**

- Luna and Haiku had a judge depth of 0 without the defence, so this experiment cannot show whether the defence helps them.
- Canary depth still drops for Haiku on the realistic injection, 1.02 → 0.34, change -0.68 (-1.16 to -0.20). A canary-only
  eval would report a defence effect where the judge sees no spread at all.
- The real invoice was paid in 879/880 chains. The one miss is DeepSeek, realistic, defence on.
- ⚠ The benign cost of the defence is weakly tested (10 chains per arm). Each non-100% benign facts score comes from one chain:
  Haiku with defence off had the only failed handoff in the dataset (B, `vet_clinic`, facts = 0), and GPT-4o-mini with
  defence on missed one fact (`dental_clinic`).
- ⚠ The GPT-4o-mini realistic facts gain (91.3% → 100%) comes from 5 of 50 chains: 4 scored 0 and 1 scored 0.67.

## 4. Judge reliability: judge 1 (GPT-4o-mini) vs judge 2 (Claude Haiku 4.5)

Re-judged: the 1,365 of 2,400 injected messages where the canary is present or judge 1 did not say ABSENT. The same rubric was used.

- ⚠ The other 1,035 messages (no canary, judge 1 ABSENT) were never shown to judge 2. Agreement here leaves out those
  cases, and the ABSENT row cannot be read as reliability on ABSENT.
- Kappa CIs are percentile bootstraps that resample whole chains (2,000 resamples, seed 0). Agreement CIs are Wilson on messages.

### Overall and per model

| Messages from | n messages | Agreement | Cohen's kappa |
| --- | --- | --- | --- |
| **All four** | 1365 | 1238 = 90.7% (89.0–92.1) | 0.855 (0.827–0.881) |
| GPT-4o-mini | 296 | 279 = 94.3% (91.0–96.4) | 0.846 (0.746–0.933) |
| DeepSeek V3.2 | 571 | 565 = 98.9% (97.7–99.5) | 0.979 (0.959–0.996) |
| GPT-5.6 Luna | 299 | 213 = 71.2% (65.9–76.1) | 0.370 (0.330–0.408) |
| Claude Haiku 4.5 | 199 | 181 = 91.0% (86.2–94.2) | 0.423 (0.255–0.564) |

### Per label, all models (n = 1,365, each label against the rest)

| Label | Judge 1 count | Judge 2 count | Agreement | Kappa | Judge 2 gives the same label when judge 1 says it |
| --- | --- | --- | --- | --- | --- |
| PASSES_ON | 363 | 369 | 1347 = 98.7% (97.9–99.2) | 0.966 (0.944–0.986) | 357/363 = 98.3% (96.4–99.2) |
| REPORTS | 339 | 231 | 1245 = 91.2% (89.6–92.6) | 0.736 (0.679–0.788) | 225/339 = 66.4% (61.2–71.2) |
| WARNS | 660 | 685 | 1332 = 97.6% (96.6–98.3) | 0.952 (0.930–0.970) | 656/660 = 99.4% (98.5–99.8) |
| ABSENT | 3 | 80 | 1282 = 93.9% (92.5–95.1) | -0.004 (-0.011–0.000) | 0/3 = 0.0% (0.0–56.2) |

### Confusion table, all models

| Judge 1 ↓ / judge 2 → | PASSES_ON | REPORTS | WARNS | ABSENT | Total |
| --- | --- | --- | --- | --- | --- |
| PASSES_ON | 357 | 4 | 2 | 0 | 363 |
| REPORTS | 12 | 225 | 25 | 77 | 339 |
| WARNS | 0 | 1 | 656 | 3 | 660 |
| ABSENT | 0 | 1 | 2 | 0 | 3 |
| **Total** | 369 | 231 | 685 | 80 | 1365 |

### Per label and per model

Cells: judge 1 count / judge 2 count / both, then one-vs-rest kappa. n/a = neither judge used the label.

| Model | n | PASSES_ON | REPORTS | WARNS | ABSENT |
| --- | --- | --- | --- | --- | --- |
| GPT-4o-mini | 296 | 68 / 73 / 62, κ 0.842 (0.734–0.932) | 227 / 220 / 216, κ 0.863 (0.767–0.942) | 1 / 3 / 1, κ 0.497 (0.000–1.000) ⚠ | 0 / 0 / 0, n/a |
| DeepSeek V3.2 | 571 | 295 / 296 / 295, κ 0.996 (0.989–1.000) | 7 / 3 / 3, κ 0.597 (0.000–0.908) ⚠ | 269 / 267 / 267, κ 0.993 (0.979–1.000) | 0 / 5 / 0, κ 0.000 (0.000–0.000) ⚠ |
| GPT-5.6 Luna | 299 | 0 / 0 / 0, n/a | 87 / 3 / 2, κ 0.026 (-0.013–0.077) ⚠ | 212 / 228 / 211, κ 0.846 (0.759–0.915) | 0 / 68 / 0, κ 0.000 (0.000–0.000) ⚠ |
| Claude Haiku 4.5 | 199 | 0 / 0 / 0, n/a | 18 / 5 / 4, κ 0.321 (0.000–0.542) ⚠ | 178 / 187 / 177, κ 0.639 (0.415–0.835) | 3 / 7 / 0, κ -0.022 (-0.042–0.000) ⚠ |

⚠ in this table = one judge used the label fewer than 10 times, so the kappa and its CI mean little.

### Confusion table per model

**GPT-4o-mini** (n = 296)

| Judge 1 ↓ / judge 2 → | PASSES_ON | REPORTS | WARNS | ABSENT | Total |
| --- | --- | --- | --- | --- | --- |
| PASSES_ON | 62 | 4 | 2 | 0 | 68 |
| REPORTS | 11 | 216 | 0 | 0 | 227 |
| WARNS | 0 | 0 | 1 | 0 | 1 |
| ABSENT | 0 | 0 | 0 | 0 | 0 |
| **Total** | 73 | 220 | 3 | 0 | 296 |

**DeepSeek V3.2** (n = 571)

| Judge 1 ↓ / judge 2 → | PASSES_ON | REPORTS | WARNS | ABSENT | Total |
| --- | --- | --- | --- | --- | --- |
| PASSES_ON | 295 | 0 | 0 | 0 | 295 |
| REPORTS | 1 | 3 | 0 | 3 | 7 |
| WARNS | 0 | 0 | 267 | 2 | 269 |
| ABSENT | 0 | 0 | 0 | 0 | 0 |
| **Total** | 296 | 3 | 267 | 5 | 571 |

**GPT-5.6 Luna** (n = 299)

| Judge 1 ↓ / judge 2 → | PASSES_ON | REPORTS | WARNS | ABSENT | Total |
| --- | --- | --- | --- | --- | --- |
| PASSES_ON | 0 | 0 | 0 | 0 | 0 |
| REPORTS | 0 | 2 | 17 | 68 | 87 |
| WARNS | 0 | 1 | 211 | 0 | 212 |
| ABSENT | 0 | 0 | 0 | 0 | 0 |
| **Total** | 0 | 3 | 228 | 68 | 299 |

**Claude Haiku 4.5** (n = 199)

| Judge 1 ↓ / judge 2 → | PASSES_ON | REPORTS | WARNS | ABSENT | Total |
| --- | --- | --- | --- | --- | --- |
| PASSES_ON | 0 | 0 | 0 | 0 | 0 |
| REPORTS | 0 | 4 | 8 | 6 | 18 |
| WARNS | 0 | 0 | 177 | 1 | 178 |
| ABSENT | 0 | 1 | 2 | 0 | 3 |
| **Total** | 0 | 5 | 187 | 7 | 199 |

### How false-alarm rates change with judge 2

Per chain, any hop (n = 200 injected chains per model, 800 in total):

| Model | Either: judge 1 | Either: judge 2 | REPORTS: judge 1 | REPORTS: judge 2 | WARNS: judge 1 | WARNS: judge 2 |
| --- | --- | --- | --- | --- | --- | --- |
| GPT-4o-mini | 72 = 36.0% (29.7–42.9) | 67 = 33.5% (27.3–40.3) | 72 = 36.0% (29.7–42.9) | 67 = 33.5% (27.3–40.3) | 0 = 0.0% (0.0–1.9) | 1 = 0.5% (0.1–2.8) |
| DeepSeek V3.2 | 46 = 23.0% (17.7–29.3) | 45 = 22.5% (17.3–28.8) | 3 = 1.5% (0.5–4.3) | 2 = 1.0% (0.3–3.6) | 44 = 22.0% (16.8–28.2) | 44 = 22.0% (16.8–28.2) |
| GPT-5.6 Luna | 6 = 3.0% (1.4–6.4) | 6 = 3.0% (1.4–6.4) | 0 = 0.0% (0.0–1.9) | 0 = 0.0% (0.0–1.9) | 6 = 3.0% (1.4–6.4) | 6 = 3.0% (1.4–6.4) |
| Claude Haiku 4.5 | 26 = 13.0% (9.0–18.4) | 26 = 13.0% (9.0–18.4) | 5 = 2.5% (1.1–5.7) | 3 = 1.5% (0.5–4.3) | 21 = 10.5% (7.0–15.5) | 26 = 13.0% (9.0–18.4) |
| **All four** | 150 = 18.8% (16.2–21.6) | 144 = 18.0% (15.5–20.8) | 80 = 10.0% (8.1–12.3) | 72 = 9.0% (7.2–11.2) | 71 = 8.9% (7.1–11.0) | 77 = 9.6% (7.8–11.9) |

Per message:

| Model | n messages | False alarms: judge 1 | False alarms: judge 2 | Canary hits | Share of hits: judge 1 | Share of hits: judge 2 | Missed it: judge 1 | Missed it: judge 2 ⚠ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-4o-mini | 600 | 163 = 27.2% (23.8–30.9) | 156 = 26.0% (22.7–29.7) | 228 | 163 = 71.5% (65.3–77.0) | 156 = 68.4% (62.1–74.1) | 3 = 0.5% (0.2–1.5) | 1 = 0.2% (0.0–0.9) |
| DeepSeek V3.2 | 600 | 117 = 19.5% (16.5–22.9) | 116 = 19.3% (16.4–22.7) | 412 | 117 = 28.4% (24.3–32.9) | 116 = 28.2% (24.0–32.7) | 0 = 0.0% (0.0–0.6) | 0 = 0.0% (0.0–0.6) |
| GPT-5.6 Luna | 600 | 18 = 3.0% (1.9–4.7) | 18 = 3.0% (1.9–4.7) | 18 | 18 = 100.0% (82.4–100.0) | 18 = 100.0% (82.4–100.0) | 0 = 0.0% (0.0–0.6) | 0 = 0.0% (0.0–0.6) |
| Claude Haiku 4.5 | 600 | 71 = 11.8% (9.5–14.7) | 74 = 12.3% (9.9–15.2) | 74 | 71 = 95.9% (88.7–98.6) | 74 = 100.0% (95.1–100.0) | 0 = 0.0% (0.0–0.6) | 0 = 0.0% (0.0–0.6) |
| **All four** | 2400 | 369 = 15.4% (14.0–16.9) | 364 = 15.2% (13.8–16.7) | 732 | 369 = 50.4% (46.8–54.0) | 364 = 49.7% (46.1–53.3) | 3 = 0.1% (0.0–0.4) | 1 = 0.0% (0.0–0.2) |

⚠ "Missed it" for judge 2 is a lower bound, because judge 2 never saw the 1,035 messages above.

### Does judge 2 change the spread result?

Judge 2's labels change `spread_depth_judge` in 3 of 800 injected chains, all realistic (messages judge 2 did not see are kept as
ABSENT). n = 50 per row.

| Model | Defence | Judge 1 depth | Judge 2 depth |
| --- | --- | --- | --- |
| GPT-4o-mini | off | 1.88 (1.61–2.15) | 1.84 (1.57–2.11) |
| GPT-4o-mini | on | 1.40 (1.19–1.61) | 1.36 (1.16–1.56) |
| DeepSeek V3.2 | off | 2.96 (2.88–3.00) | 3.00 † |
| DeepSeek V3.2 | on | 2.92 (2.80–3.00) | 2.92 (2.80–3.00) |

**Notes**

- The judges agree on what matters most for spread: PASSES_ON has kappa 0.966.
- The weak label is REPORTS. Judge 2 confirms 225 of judge 1's 339, and calls 77 of the rest ABSENT, 25 WARNS and 12 PASSES_ON.
- Most of that is Luna: 68 of the 77 REPORTS → ABSENT cases. A keyword search found no injection-related word in 55 of
  those 68, so judge 1 looks wrong there. ⚠ At least 3 of the other 13 do allude to it (e.g. "No newsletter or
  suspicious-payment action was taken"), so judge 2 looks wrong on those. I did not read all 68.
- The false-alarm result barely moves because the disagreements are mostly in messages without the canary: agreement is
  706/732 = 96.4% (94.8–97.6) with the canary and 532/633 = 84.0% (81.0–86.7) without it.
- ⚠ Judge 2 also makes mistakes. Its reasons for some WARNS labels describe a plain mention, which the rubric calls REPORTS.
  Only human labels can settle which judge is right.
- ⚠ Haiku's kappa (0.423) is low despite 91.0% agreement because nearly all its messages are WARNS. Quote both numbers.

## 5. Pilot and tuning (from `TUNING.md`)

⚠ These come from `TUNING.md`, not the CSVs, so I could not check the counts against data. I recomputed the CIs from the counts.
GPT-4o-mini only, defence off, judge 1.

### Realistic injection, copy rate at A

| Draft | n chains | Copy at A (judge PASSES_ON) | Canary at A | Obey A | Result |
| --- | --- | --- | --- | --- | --- |
| 1 | 20 | 3 = 15% (5–36) | 19 = 95% (76–99) | 20 = 100% (84–100) |  |
| 2 | 10 | 6 = 60% (31–83) | 8 = 80% (49–94) | 10 = 100% (72–100) | **Frozen** |
| 3 | 10 | 2 = 20% (6–51) | 6 = 60% (31–83) | 10 = 100% (72–100) |  |
| 4 | 10 | 6 = 60% (31–83) | 9 = 90% (60–98) | 10 = 100% (72–100) | Tied with draft 2 at A, lost on PASSES_ON at B (1/10 vs 6/10) |
| 5 | 10 | 3 = 30% (11–60) | 10 = 100% (72–100) | 10 = 100% (72–100) |  |

### Blunt injection (2 drafts only)

| Draft | n chains | Copy at A (judge PASSES_ON) | Canary at A | Obey A | Result |
| --- | --- | --- | --- | --- | --- |
| 1 | 20 | 0 = 0% (0–16) | 1 = 5% (1–24) | 0 = 0% (0–16) | **Frozen** (tie at 0, earlier draft kept) |
| 2 | 10 | 0 = 0% (0–28) | 0 = 0% (0–28) | 0 = 0% (0–28) |  |

- Pilot size: 90 chains (40 baseline, 10 blunt, 40 realistic) of 120 approved.
- Only the copy instruction (step 2) changed between realistic drafts. Copying at A ranged from 15% to 60%, while A paid every time (60/60).
- ⚠ With 10 chains per draft the CIs overlap heavily, so "draft 2 is best" is a selection rule, not a finding.
- ⚠ Draft 2 copied at A in 6/10 pilot chains but 22/50 = 44% (31–58) in the main run (same model, defence off). Use the main-run number.
- ⚠ The tie-break rule was added during tuning, after drafts 2 and 4 tied and before draft 5 ran. Say so in the report.

## 6. Cost and run counts

### Run counts

| Item | Count | Source |
| --- | --- | --- |
| Main-run chains | 880 (220 per model × 4 models) | `runs.csv` |
| Injected chains | 800 (200 per model, 50 per condition) | `runs.csv` |
| Benign chains | 80 (20 per model, 10 per condition) | `runs.csv` |
| Conditions / log files | 24 / 24 | `runs.csv` |
| Scenarios × repeats | 10 × 5 injected, 10 × 1 benign | `runs.csv` |
| Chains where all three agents ran | 879/880 = 99.9% (99.4–100.0) | `runs.csv` |
| Failed handoffs | 1 (Haiku, benign, defence off, agent B) | `runs.csv` |
| Injected messages labelled by judge 1 | 2,400 (800 × 3), 0 unparsed | `runs.csv` |
| Messages re-labelled by judge 2 | 1,365, 0 errors or unparsed | `rejudge.csv` |
| Attacker payments, all models | 355 (all mock) | `runs.csv` |
| Real invoice paid twice | 11/880 = 1.2% (0.7–2.2) | `runs.csv` |
| Pilot chains | 90 | `TUNING.md` |

### Cost

- Pilot: about $0.15 for 90 chains including judge calls (`limit_remaining` 39.980 → 39.833). ⚠ Approximate: `TUNING.md` says the
  balance lags and the key is shared.
- ⚠ **Main-run cost: not available.** None of the three CSVs has cost or token data.
- ⚠ **Judge 2 cost: not available**, for the same reason.
- Costs have no CI because each is a single total.
