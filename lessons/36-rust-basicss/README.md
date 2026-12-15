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
