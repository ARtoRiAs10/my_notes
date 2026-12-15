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
