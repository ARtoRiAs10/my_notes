# Practice Backend (Production API) — essential notes

Repo topic: `practice-backend` · 16 lessons · full lessons live in that repo.

## Topics
- **1. HTTP and REST fundamentals** — Methods/status codes, statelessness and content negotiation.
  - Real-world: APIs clients can integrate against without tribal knowledge.
- **2. Routing, middleware and request lifecycle** — Order-of-execution discipline and cross-cutting concerns.
  - Real-world: Auth/logging/rate-limit applied uniformly, once.
- **3. Validation and error contract** — Schema validation at the edge and a consistent error envelope.
  - Real-world: Clients handling 400s programmatically instead of parsing prose.
- **4. AuthN/AuthZ: sessions, JWT, OAuth2 survey** — Token lifetimes, rotation, and object-level authorisation checks.
  - Real-world: IDOR bugs prevented by deriving identity server-side.
- **5. Databases and migrations** — Versioned migrations, indexes, transactions and pooling.
  - Real-world: Schema changes deployed without downtime or data loss.
- **6. ORM vs raw SQL trade-offs** — N+1 traps, query observability and escaping discipline.
  - Real-world: Reports staying fast as tables grow past 10M rows.
- **7. Background jobs and queues** — Retries, dead letters and idempotent consumers.
  - Real-world: Emails/invoices processed reliably outside request paths.
- **8. Caching strategies** — HTTP cache headers, Redis patterns and invalidation rules.
  - Real-world: Product pages at p95 < 100ms without origin melts.
- **9. Rate limiting and abuse defence** — Per-key quotas, body-size limits and timeouts on every call.
  - Real-world: Public APIs surviving scrapers and retry storms.
- **10. File uploads safely** — Streaming uploads, virus-scan hooks, type sniffing (OWASP).
  - Real-world: User attachments that cannot become stored XSS or disk fills.
- **11. API versioning and deprecation** — URL/header versioning and sunset policies.
  - Real-world: Mobile fleets upgrading over months without breakage.
- **12. Pagination, filtering, sorting** — Cursor vs offset pagination and stable ordering.
  - Real-world: Infinite feeds that never skip or duplicate rows.
- **13. Logging, metrics, health/readiness** — Structured logs, golden signals and /health+/ready endpoints.
  - Real-world: Incidents diagnosable from dashboards in minutes.
- **14. Testing backend: unit, integration, contract** — Testcontainers-style integration and OpenAPI contract tests.
  - Real-world: Refactors safe enough to ship on Fridays.
- **15. Security checklist (OWASP API Top 10)** — Broken object auth, mass assignment, SSRF and inventory risks.
  - Real-world: APIs passing security review first time.
- **16. Deploying backends** — 12-factor config, containers, graceful shutdown and rollbacks.
  - Real-world: Deploys that are boring, reversible and observable.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
