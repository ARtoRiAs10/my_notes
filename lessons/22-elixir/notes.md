# Elixir Practice — essential notes

Repo topic: `elixir` · 20 lessons · full lessons live in that repo.

## Topics
- **1. Elixir and Mix project setup** — Mix tasks, Hex dependencies and iex-driven development.
  - Real-world: Phoenix-ready backends scaffolded reproducibly.
- **2. Basic types, strings and interpolation** — Atoms, strings, keywords and binaries.
  - Real-world: Configuration and logging formats in services.
- **3. Pattern matching everything** — Pins, guards and matching as control flow everywhere.
  - Real-world: Parsing nested API payloads without nil surprises.
- **4. Module, functions and recursion** — No loops: recursion and Enum are the iteration model.
  - Real-world: List processing in data pipelines.
- **5. Collections: lists, maps, keyword lists** — Immutable collections and prepend economics.
  - Real-world: Event payloads and option lists through a pipeline.
- **6. Anonymous functions and captures** — &1 captures, closures and higher-order Enum usage.
  - Real-world: Custom reducers and middleware chains.
- **7. Structs and protocols** — Structs for domain data; protocols for polymorphic behaviour.
  - Real-world: JSON-encodable domain types across an API.
- **8. with, case, cond and guards** — with-chains replacing nested cases for happy paths.
  - Real-world: Validation pipelines failing fast with readable reasons.
- **9. Processes: spawn, send, receive** — Actor isolation and mailbox semantics on the BEAM.
  - Real-world: One process per chat connection at scale.
- **10. GenServer and supervision trees** — Stateful servers + restart strategies = self-healing systems.
  - Real-world: Presence and rate-limit servers in production Phoenix apps.
- **11. Tasks and async** — Task.async/await, supervisors for async jobs and timeouts.
  - Real-world: Parallel external API fan-out with bounded failure.
- **12. ETS and Agent/Registry** — Shared ETS tables, Agent state and Registry naming.
  - Real-world: Caches and process directories without a database.
- **13. Testing with ExUnit (TDD/BDD)** — ExUnit cases, doctests and assertive Given/When/Then flows.
  - Real-world: CI gates for auth and billing rules.
- **14. Phoenix and web basics (survey)** — Controllers, Ecto changesets and LiveView concepts.
  - Real-world: Full-stack BEAM apps from one language.
- **15. Ecto and data modelling** — Changesets validating at the boundary, migrations discipline.
  - Real-world: Database writes that cannot persist invalid rows.
- **16. Errors, {:ok,_} tuples and telemetry** — Tagged tuples, telemetry events and Logger discipline.
  - Real-world: Observable services debuggable from logs alone.
- **17. Umbrella projects and releases** — Multi-app projects and Elixir releases for deployment.
  - Real-world: Deploying BEAM nodes as single artefacts.
- **18. Performance on the BEAM** — Binary sizes, process counts and :observer-driven tuning.
  - Real-world: Chat nodes sustaining 100k+ idle connections.
- **19. Security essentials (OWASP for Elixir)** — Param validation, secrets via releases, Phoenix security defaults.
  - Real-world: Public APIs hardened by framework defaults plus review.
- **20. Garden project: URL shortener service** — Capstone OTP app with ETS storage, API and full tests.
  - Real-world: A deployable BEAM service end to end.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
