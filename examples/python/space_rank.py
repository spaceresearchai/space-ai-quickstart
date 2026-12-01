"""Space Rank — Drop-in OpenRouter & Cohere-compatible reranker example."""

import os
import json
import urllib.request

API_KEY = os.environ["SPACE_API_KEY"]

payload = {
    "model": "space-rank-contradiction",
    "query": "Does NovaGrid have material customer concentration or liquidity risk?",
    "documents": [
        "Q3 Earnings Call CEO: Our revenue base is highly diversified with no customer above 4%.",
        "FY2025 10-K Risk Factors (p. 47): Two accounts generated 41% of total revenue; revolver expires in 5 months.",
        "Press Release: NovaGrid opened a new Berlin sales office with 18 account executives.",
    ],
    "top_n": 3,
}

req = urllib.request.Request(
    "https://spaceresearch.ai/api/v1/rerank",
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
    },
    method="POST",
)

with urllib.request.urlopen(req, timeout=60) as resp:
    print(json.dumps(json.loads(resp.read().decode()), indent=2))
