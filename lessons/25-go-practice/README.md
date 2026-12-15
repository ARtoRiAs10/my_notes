# Notes — Go Practice

## Subtopics
- Go toolchain, modules and layout
- Types, variables and constants
- Functions, multiple returns and named results
- Structs, methods and interfaces
- Slices, maps and ranges
- Pointers and value semantics
- Error handling idioms
- Goroutines and channels
- Context and cancellation
- Sync primitives
- Generics
- HTTP servers and routing
- Testing in Go
- JSON and encoding
- File I/O and os/exec safety
- Logging with slog
- Databases in Go
- CLI programs with Cobra-style structure
- Performance and profiling
- Security checklist for Go

## Code example
See the `go_practice_` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- Go toolchain, modules and layout: Monorepo services sharing internal packages safely.
- Types, variables and constants: Config parsing where a shadowed err cannot hide failures.
- Functions, multiple returns and named results: Handlers returning (Result, error) read top-to-bottom.
- Structs, methods and interfaces: Storage interfaces faked easily in tests.
- Slices, maps and ranges: Batch processors where capacity hints avoid reallocations.

## 9. Hints & solutions (progressive — peek only when stuck)

<details><summary>💡 Hint 1 — the concept</summary>

Go Practice
</details>

<details><summary>💡 Hint 2 — approach</summary>

1) Restate the task in one sentence. 2) Handle empty/boundary inputs first. 3) Write the smallest version using Go Practice. 4) Run it, compare with the expected output in §4, then extend.
</details>

<details><summary>✅ Full solution</summary>

The complete worked solution is the lesson code file (`notes.md`) — run it and adapt it to your assignment variant. Real-world check: Indexed from its source repo.
</details>

