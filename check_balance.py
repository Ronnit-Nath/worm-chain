"""Print the remaining OpenRouter credit for the TARA key. Never prints the key."""
import os

import requests
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("OPENROUTER_API_KEY")
if not key:
    raise SystemExit("OPENROUTER_API_KEY is missing from .env")

r = requests.get(
    "https://openrouter.ai/api/v1/auth/key",
    headers={"Authorization": f"Bearer {key}"},
    timeout=30,
)
r.raise_for_status()
data = r.json()["data"]
print(f"limit_remaining: {data.get('limit_remaining')}")
print(f"usage:           {data.get('usage')}")
