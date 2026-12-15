# Chatbot (OpenRouter, Free Models) — essential notes

Repo topic: `chatbot` · 12 lessons · full lessons live in that repo.

## Topics
- **1. Chatbot architecture** — Stateless request/response vs sessionful conversations and their storage needs.
  - Real-world: Support bots that remember context without leaking it between users.
- **2. OpenRouter free-tier models** — Using router with free model slugs, fallbacks and rate-limit behaviour.
  - Real-world: A chatbot costing $0 in tokens while learning prompt design.
- **3. Prompt design and system prompts** — Versioned system prompts, tone constraints and injection-aware wording.
  - Real-world: Bots that stay on-topic under adversarial user input.
- **4. Conversation state design** — Windowed history, summarisation triggers and per-user isolation.
  - Real-world: Long chats that stay coherent without unbounded token bills.
- **5. Streaming responses** — SSE/token streaming and client-side rendering.
  - Real-world: Answers appearing word-by-word instead of after 20s.
- **6. Tool/function calling patterns** — Schema-validated tool calls; never let model output authorise actions.
  - Real-world: Bots that look up orders but cannot issue refunds unauthenticated.
- **7. Retries, timeouts, fallbacks** — Backoff with jitter, provider fallback chains and circuit breakers.
  - Real-world: Public bots surviving provider 429s gracefully.
- **8. Cost and rate accounting** — Per-request token metering and budget alerts.
  - Real-world: Finance-visible AI spend per feature.
- **9. Evaluation golden sets** — Fixed Q/A pairs scored for correctness and refusal behaviour.
  - Real-world: Prompt changes regression-tested like code.
- **10. Safety: injection, PII, moderation** — Treating user text as untrusted; redacting secrets/PII from logs.
  - Real-world: Bots safe to expose on a public website (OWASP LLM Top 10).
- **11. Testing chatbots (mocked LLM)** — Deterministic fake providers so CI never calls the network.
  - Real-world: Fast offline tests for routing, fallbacks and prompts.
- **12. Deploying a chatbot** — 12-factor config, containerisation and health endpoints.
  - Real-world: GitHub→container→cloud with one env var changing models.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
