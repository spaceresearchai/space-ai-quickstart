import { createWalletClient, http } from "viem";
import { privateKeyToAccount } from "viem/accounts";
import { base } from "viem/chains";
import { wrapFetchWithPayment } from "x402-fetch";

const pk = process.env.BASE_PRIVATE_KEY;
if (!pk || !pk.startsWith("0x")) {
  console.error("Set BASE_PRIVATE_KEY=0x... (a Base wallet holding at least 0.01 USDC).");
  process.exit(1);
}

const account = privateKeyToAccount(pk);
const walletClient = createWalletClient({
  account,
  chain: base,
  transport: http(),
});

// Allow up to 0.01 USDC per call (Space AI charges 0.002 USDC)
const fetchWithPayment = wrapFetchWithPayment(fetch, walletClient, BigInt(10_000));

const endpoint = process.env.SPACE_ENDPOINT || "https://spaceresearch.ai/api/v1/decisions";
const payload =
  endpoint.endsWith("/rerank")
    ? {
        model: "space-rank-contradiction",
        query: "Does NovaGrid have material customer concentration risk?",
        documents: [
          "CEO Earnings Call: No single customer exceeds 4% of revenue.",
          "FY2025 10-K Risk Factors: Top 2 accounts generated 41% of total revenue.",
        ],
        top_n: 2,
      }
    : {
        model: "space-decide-truth",
        state: {
          user_prompt: "What did Apple (AAPL) close at yesterday?",
          assistant_reply: "Apple closed yesterday at $183.73 per share.",
        },
        questions: {
          is_hallucination: {
            type: "noul",
            instructions: "Does the assistant fabricate an unverified live market price?",
          },
        },
      };

console.log(`Calling ${endpoint} via x402 (Base USDC, payer ${account.address})...`);
const res = await fetchWithPayment(endpoint, {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(payload),
});

console.log("HTTP:", res.status);
console.log("Payment Rail:", res.headers.get("x-space-payment-rail"));
console.log("Payment Receipt Header:", res.headers.get("payment-response") || res.headers.get("x-payment-response"));
console.log(JSON.stringify(await res.json(), null, 2));
