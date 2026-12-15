# Go Practice — essential notes

Repo topic: `go_practice_` · 20 lessons · full lessons live in that repo.

## Topics
- **1. Go toolchain, modules and layout** — go.mod, cmd/internal/pkg layout and gofmt discipline.
  - Real-world: Monorepo services sharing internal packages safely.
- **2. Types, variables and constants** — Static typing, inference, iota enums and shadowing traps.
  - Real-world: Config parsing where a shadowed err cannot hide failures.
- **3. Functions, multiple returns and named results** — Idiomatic error returns and deferred cleanup ordering.
  - Real-world: Handlers returning (Result, error) read top-to-bottom.
- **4. Structs, methods and interfaces** — Composition over inheritance; interfaces defined by consumers.
  - Real-world: Storage interfaces faked easily in tests.
- **5. Slices, maps and ranges** — Append growth, map iteration randomness and nil vs empty.
  - Real-world: Batch processors where capacity hints avoid reallocations.
- **6. Pointers and value semantics** — When to pass pointers, escaping analysis basics.
  - Real-world: Large structs moved by reference in hot paths.
- **7. Error handling idioms** — Wrapping with %w, errors.Is/As and sentinel errors.
  - Real-world: API error mapping that preserves causes for logs.
- **8. Goroutines and channels** — CSP concurrency, select, fan-out/fan-in and leak prevention.
  - Real-world: Pipelines processing files in parallel with bounded workers.
- **9. Context and cancellation** — context.WithTimeout, propagation and goroutine etiquette.
  - Real-world: Request-scoped cancellation stopping downstream DB calls.
- **10. Sync primitives** — Mutex/RWMutex, sync.Map, Once and WaitGroup patterns.
  - Real-world: In-memory caches safe under concurrent load.
- **11. Generics** — Type parameters for collections and constraints packages.
  - Real-world: A generic stack/queue reused instead of code copies.
- **12. HTTP servers and routing** — net/http patterns, middleware chaining and graceful shutdown.
  - Real-world: Production APIs with timeouts and health endpoints.
- **13. Testing in Go** — Table-driven tests, fuzzing basics, race detector and BDD-style specs.
  - Real-world: CI gates running -race so data races fail the build.
- **14. JSON and encoding** — Struct tags, DisallowUnknownFields and streaming decoders.
  - Real-world: Strict webhook payload parsing that rejects surprises.
- **15. File I/O and os/exec safety** — Path handling, atomic writes and avoiding shell injection.
  - Real-world: Build tools invoking compilers without shell strings.
- **16. Logging with slog** — Structured logs, levels and secret redaction.
  - Real-world: Observability parity across microservices.
- **17. Databases in Go** — database/sql pooling, migrations and context-scoped queries.
  - Real-world: Services with bounded pools that survive traffic spikes.
- **18. CLI programs with Cobra-style structure** — Command trees, flags, exit codes and help quality.
  - Real-world: Internal tools operators can trust at 3am.
- **19. Performance and profiling** — pprof CPU/heap profiles and benchmark discipline.
  - Real-world: Cutting p95 latency by finding the dominant allocation.
- **20. Security checklist for Go** — Input limits, timeouts everywhere, dependency audits (govulncheck).
  - Real-world: Hardened public APIs per OWASP.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
