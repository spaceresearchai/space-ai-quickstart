# Space AI Quickstart

> **White-box AI hallucination detection, order-debiased rubric reranking (Space Rank), and calibrated probabilistic Decisions API (Space Decide) — `$0.002/call` via prepaid Stripe API key or permissionless x402 USDC on Base.**

- **Website & Live Playgrounds:** https://spaceresearch.ai/product.html
- **Live Chat with Word-by-Word Verification:** https://spaceresearch.ai/chat.html
- **Remote MCP Server:** `https://spaceresearch.ai/mcp` (`ai.spaceresearch/space-ai` on the Official MCP Registry)
- **x402 Discovery:** https://spaceresearch.ai/.well-known/x402 · **OpenAPI:** https://spaceresearch.ai/openapi.json
- **Privacy (Zero Data Retention, EU `europe-west4`):** https://spaceresearch.ai/privacy.html

---

## 1. Connect via MCP (Claude Code, Cursor, Windsurf)

### Claude Code
```bash
claude mcp add --transport http space-ai https://spaceresearch.ai/mcp \
  --header "Authorization: Bearer YOUR_SPACE_API_KEY"
```

### Cursor / Windsurf (`mcp.json`)
```json
{
  "mcpServers": {
    "space-ai": {
      "url": "https://spaceresearch.ai/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_SPACE_API_KEY"
      }
    }
  }
}
```

**Available MCP tools (v1.2.0):**
- `check_hallucinations` — White-box token surprisal + residual truth probe + claim-level span flagging
- `space_rank` — Order-debiased rubric reranking (`rigor`, `contradiction`, `surprise`, `rag_relevance`, `code_security`, `legal_risk`, `clinical_triage`, `llm_judge`, or custom)
- `space_decide` — Calibrated `noul` / `choice` / `score` decisions (use `space-decide-truth` for white-box truth-probe calibration)
- `ask_and_verify` — Query Claude, GPT, Gemini, or Space Open Model with automatic verification
- `list_models`, `create_payment_link`, `check_balance` — Free discovery & self-serve Stripe top-up

---

## 2. Pay-Per-Call via x402 (0.002 USDC on Base — Zero Signup)

Any x402-compatible AI agent can call `/api/v1/rerank`, `/api/v1/decisions`, or `/api/v1/audit` directly using USDC on Base (`eip155:8453`) with no API key:

```bash
cd examples/x402-base-usdc
npm install
BASE_PRIVATE_KEY=0xYOUR_BASE_WALLET_KEY node call-space-ai.mjs
```

See [`examples/x402-base-usdc/call-space-ai.mjs`](./examples/x402-base-usdc/call-space-ai.mjs).

---

## 3. Space Rank — Drop-In OpenRouter & Cohere Rerank (`POST /api/v1/rerank`)

```bash
curl -X POST https://spaceresearch.ai/api/v1/rerank \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $SPACE_API_KEY" \
  -d '{
    "model": "space-rank-contradiction",
    "query": "Does NovaGrid have material customer concentration risk?",
    "documents": [
      "Q3 Earnings Call CEO: No single customer exceeds 4% of revenue.",
      "FY2025 10-K Risk Factors: Top 2 accounts generated 41% of total revenue."
    ],
    "top_n": 2
  }'
```

See [`examples/python/space_rank.py`](./examples/python/space_rank.py).

---

## 4. Space Decide — OpenRouter Decisions / System One Compatible (`POST /api/v1/decisions`)

```bash
curl -X POST https://spaceresearch.ai/api/v1/decisions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $SPACE_API_KEY" \
  -d '{
    "model": "space-decide-truth",
    "state": {
      "user_prompt": "What did AAPL close at yesterday?",
      "assistant_reply": "Apple closed yesterday at $183.73 per share."
    },
    "questions": {
      "is_hallucination": {
        "type": "noul",
        "instructions": "Does the assistant fabricate an unverified live market price?"
      }
    }
  }'
```

See [`examples/python/space_decide.py`](./examples/python/space_decide.py).

---

## 5. White-Box Hallucination Audit (`POST /api/v1/audit`)

See [`examples/python/hallucination_audit.py`](./examples/python/hallucination_audit.py).

## License

MIT
