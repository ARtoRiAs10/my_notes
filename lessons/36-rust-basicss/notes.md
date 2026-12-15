# Rust Basics (Production Track) — essential notes

Repo topic: `rust_basicss` · 20 lessons · full lessons live in that repo.

## Topics
- **1. Rust toolchain: cargo, rustc, clippy** — Project layout, editions and lint-driven development.
  - Real-world: Teams shipping warning-clean crates to crates.io.
- **2. Ownership and moves** — Move semantics, Copy types and ownership transfer rules.
  - Real-world: Buffers handed between pipeline stages without clones.
- **3. Borrowing and lifetimes** — & vs &mut, lifetime elision and 'static traps.
  - Real-world: APIs that compile-time guarantee no use-after-free.
- **4. References, slices and smart pointers** — Box/Rc/Arc trade-offs and when each is warranted.
  - Real-world: Shared caches across threads with Arc<Mutex<T>>.
- **5. Structs, enums and pattern matching** — Algebraic data types making illegal states unrepresentable.
  - Real-world: State machines for connection lifecycles.
- **6. Traits and generics** — Trait bounds, dyn vs impl Trait and blanket impls.
  - Real-world: Pluggable storage backends behind one trait.
- **7. Error handling: Result and thiserror** — ? propagation, custom error enums and anyhow at boundaries.
  - Real-world: CLI tools reporting actionable errors with causes.
- **8. Collections and iterators** — Vec/HashMap choices and lazy iterator adapters.
  - Real-world: ETL transforms expressed as iterator pipelines.
- **9. Closures and Fn traits** — Capture modes and higher-order functions.
  - Real-world: Callback APIs for event-driven services.
- **10. Modules, crates and visibility** — pub(crate) discipline and workspace layouts.
  - Real-world: Monorepos where internals stay private by default.
- **11. Testing and TDD in Rust** — Unit/integration tests, proptest basics and doc tests.
  - Real-world: CI race + clippy gates for a production service.
- **12. Async Rust: Tokio basics** — Async tasks, cancellation and .await discipline.
  - Real-world: HTTP clients/servers handling thousands of idle connections.
- **13. Concurrency: threads, channels, atomics** — Message passing, Send/Sync and lock-free counters.
  - Real-world: Worker pools processing jobs with back-pressure.
- **14. Lifetimes in practice (hard cases)** — Self-referential structs, lifetimes in traits and workarounds.
  - Real-world: Parsers lending slices of borrowed buffers safely.
- **15. Macros** — macro_rules patterns and when macros hurt readability.
  - Real-world: Generated boilerplate for repetitive protocol messages.
- **16. Serde and JSON** — Derive serialisation, deny_unknown_fields and streaming.
  - Real-world: Strict webhook parsing rejecting unexpected fields.
- **17. FFI and unsafe discipline** — unsafe blocks audited, raw pointers at boundaries only.
  - Real-world: Wrapping a C library without exporting UB to users.
- **18. Profiling and performance** — cargo flamegraph, allocation counting and bench harnesses.
  - Real-world: A JSON pipeline cut from 900ms to 120ms by removing clones.
- **19. Publishing crates** — Semver, docs.rs metadata and MSRV policy.
  - Real-world: Libraries other teams can depend on for years.
- **20. Security: supply chain and audits** — cargo-audit, pinned deps and OWASP Rust guidance.
  - Real-world: SBOM-friendly releases for regulated customers.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
