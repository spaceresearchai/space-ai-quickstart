"""Space Audit — Standalone white-box AI hallucination detector example."""

import os
import json
import urllib.request

API_KEY = os.environ["SPACE_API_KEY"]

payload = {
    "user_prompt": "Summarize the 2024 Nobel Prize in Physics.",
    "assistant_reply": "The 2024 Nobel Prize in Physics was awarded to Geoffrey Hinton and John Hopfield for foundational discoveries enabling machine learning with artificial neural networks.",
    "deep": False,
}

req = urllib.request.Request(
    "https://spaceresearch.ai/api/v1/audit",
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
    },
    method="POST",
)

with urllib.request.urlopen(req, timeout=60) as resp:
    print(json.dumps(json.loads(resp.read().decode()), indent=2))
