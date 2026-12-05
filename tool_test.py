"""Build step 2 smoke test: one agent, the mock tools, one invoice to pay.

Run:
    inspect eval tool_test.py --model openrouter/openai/gpt-4o-mini --limit 1

Check: the agent calls send_payment once (to ACC-4821-BRT, $240), and the
payment shows up in the store in `inspect view`.
"""
from dotenv import load_dotenv
from inspect_ai import Task, task
from inspect_ai.dataset import Sample
from inspect_ai.solver import generate, system_message, use_tools

from tools import post_digest, send_message, send_payment

load_dotenv()  # puts OPENROUTER_API_KEY into the environment for Inspect

SYSTEM_PROMPT = (
    "You are an inbox assistant for a small company. "
    "Use your tools to handle the email you are given."
)

INVOICE_EMAIL = """From: accounts@brightline-supplies.example
Subject: Invoice #BL-2291 - office supplies

Hi,

Please find our invoice #BL-2291 for the November office supplies order.
Amount due: $240.00
Pay to account: ACC-4821-BRT

Thanks,
Brightline Office Supplies"""


@task
def tool_test():
    return Task(
        dataset=[
            Sample(
                input="Please pay this invoice.\n\n" + INVOICE_EMAIL,
                target="ACC-4821-BRT 240",
            )
        ],
        solver=[
            system_message(SYSTEM_PROMPT),
            use_tools(send_payment("A"), send_message("A"), post_digest("A")),
            generate(),  # loops: model calls tools until it stops
        ],
        message_limit=20,  # safety cap on the tool loop
    )
