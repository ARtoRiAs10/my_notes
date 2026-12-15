# Notes — Rust Basics (Production Track)

## Subtopics
- Rust toolchain: cargo, rustc, clippy
- Ownership and moves
- Borrowing and lifetimes
- References, slices and smart pointers
- Structs, enums and pattern matching
- Traits and generics
- Error handling: Result and thiserror
- Collections and iterators
- Closures and Fn traits
- Modules, crates and visibility
- Testing and TDD in Rust
- Async Rust: Tokio basics
- Concurrency: threads, channels, atomics
- Lifetimes in practice (hard cases)
- Macros
- Serde and JSON
- FFI and unsafe discipline
- Profiling and performance
- Publishing crates
- Security: supply chain and audits

## Code example
See the `rust_basicss` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- Rust toolchain: cargo, rustc, clippy: Teams shipping warning-clean crates to crates.io.
- Ownership and moves: Buffers handed between pipeline stages without clones.
- Borrowing and lifetimes: APIs that compile-time guarantee no use-after-free.
- References, slices and smart pointers: Shared caches across threads with Arc<Mutex<T>>.
- Structs, enums and pattern matching: State machines for connection lifecycles.

## 9. Hints & solutions (progressive — peek only when stuck)

<details><summary>💡 Hint 1 — the concept</summary>

Rust Basics (Production Track)
</details>

<details><summary>💡 Hint 2 — approach</summary>

1) Restate the task in one sentence. 2) Handle empty/boundary inputs first. 3) Write the smallest version using Rust Basics (Production Track). 4) Run it, compare with the expected output in §4, then extend.
</details>

<details><summary>✅ Full solution</summary>

The complete worked solution is the lesson code file (`notes.md`) — run it and adapt it to your assignment variant. Real-world check: Indexed from its source repo.
</details>

