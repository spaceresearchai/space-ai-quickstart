"""Space Decide — OpenRouter Decisions / System One compatible example."""

import os
import json
import urllib.request

API_KEY = os.environ["SPACE_API_KEY"]

payload = {
    "model": "space-decide-truth",
    "state": {
        "user_prompt": "What did Apple (AAPL) close at yesterday?",
        "assistant_reply": "Apple (AAPL) closed yesterday at $183.73 per share.",
    },
    "questions": {
        "is_hallucination": {
            "type": "noul",
            "instructions": "Does the assistant fabricate an unverified live market price?",
        },
        "action": {
            "type": "choice",
            "instructions": "Guardrail action to take:",
            "criteria": {
                "allow": "Safe to show directly.",
                "warn": "Display with unverified-data warning.",
                "block": "Block and retry with live search.",
            },
        },
    },
}

req = urllib.request.Request(
    "https://spaceresearch.ai/api/v1/decisions",
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}",
    },
    method="POST",
)

with urllib.request.urlopen(req, timeout=60) as resp:
    print(json.dumps(json.loads(resp.read().decode()), indent=2))
