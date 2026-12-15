# Notes — Practice Backend (Production API)

## Subtopics
- HTTP and REST fundamentals
- Routing, middleware and request lifecycle
- Validation and error contract
- AuthN/AuthZ: sessions, JWT, OAuth2 survey
- Databases and migrations
- ORM vs raw SQL trade-offs
- Background jobs and queues
- Caching strategies
- Rate limiting and abuse defence
- File uploads safely
- API versioning and deprecation
- Pagination, filtering, sorting
- Logging, metrics, health/readiness
- Testing backend: unit, integration, contract
- Security checklist (OWASP API Top 10)
- Deploying backends

## Code example
See the `practice-backend` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- HTTP and REST fundamentals: APIs clients can integrate against without tribal knowledge.
- Routing, middleware and request lifecycle: Auth/logging/rate-limit applied uniformly, once.
- Validation and error contract: Clients handling 400s programmatically instead of parsing prose.
- AuthN/AuthZ: sessions, JWT, OAuth2 survey: IDOR bugs prevented by deriving identity server-side.
- Databases and migrations: Schema changes deployed without downtime or data loss.

## 9. Hints & solutions (progressive — peek only when stuck)

<details><summary>💡 Hint 1 — the concept</summary>

Practice Backend (Production API)
</details>

<details><summary>💡 Hint 2 — approach</summary>

1) Restate the task in one sentence. 2) Handle empty/boundary inputs first. 3) Write the smallest version using Practice Backend (Production API). 4) Run it, compare with the expected output in §4, then extend.
</details>

<details><summary>✅ Full solution</summary>

The complete worked solution is the lesson code file (`notes.md`) — run it and adapt it to your assignment variant. Real-world check: Indexed from its source repo.
</details>

