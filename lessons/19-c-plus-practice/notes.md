# C++ Practice — essential notes

Repo topic: `c-plus_practice` · 20 lessons · full lessons live in that repo.

## Topics
- **1. C++ compilation model and toolchains** — Translation units, headers, ODR and CMake builds.
  - Real-world: Libraries that link cleanly across teams and platforms.
- **2. Values, references and RAII** — RAII resource ownership, move semantics and rule of five.
  - Real-world: File/socket handles that close on every exit path.
- **3. Pointers, arrays and bounds safety** — Preferring spans/vectors; raw pointers only at boundaries.
  - Real-world: Parsers that cannot read out of bounds on malformed input.
- **4. Control flow and functions** — Guard clauses, constexpr and inline functions.
  - Real-world: Hot loops with predictable branching for a game engine.
- **5. Classes, constructors and special members** — Construction invariants, copy/move correctness and explainable APIs.
  - Real-world: Geometry/value types safe to copy and thread through pipelines.
- **6. Templates and generics** — Function/class templates, concepts and type traits basics.
  - Real-world: Type-safe containers without code duplication.
- **7. STL containers deep dive** — vector/deque/map/unordered_map complexity and invalidation rules.
  - Real-world: Choosing structures whose asymptotics match access patterns.
- **8. STL algorithms and iterators** — sort/find/transform pipelines replacing hand loops.
  - Real-world: Data-cleaning jobs expressed declaratively and testably.
- **9. Smart pointers** — unique_ptr/shared_ptr/weak_ptr ownership models.
  - Real-world: Cyclic object graphs without leaks or double-frees.
- **10. Exceptions and noexcept** — Exception safety guarantees and error-code boundaries.
  - Real-world: Libraries whose destructors never throw during unwinding.
- **11. Move semantics and perfect forwarding** — rvalue references, std::move discipline and forwarding refs.
  - Real-world: Zero-copy buffers handed between pipeline stages.
- **12. Lambda, std::function and callbacks** — Capturing rules and callable ownership.
  - Real-world: Event handlers and async completions in GUI/engine code.
- **13. Concepts and ranges (C++20)** — Constraints with readable errors and range pipelines.
  - Real-world: Generic algorithms a compiler can diagnose clearly.
- **14. Concurrency: threads, mutex, atomics** — Data races, lock ordering and lock-free trade-offs.
  - Real-world: Thread pools feeding a physics/render pipeline.
- **15. Memory model and sanitizers** — ASan/UBSan/TSan builds catching UB in CI.
  - Real-world: Production crashes traced to a specific invalid access.
- **16. File, streams and std::format** — fstream pitfalls, std::format and binary-safe I/O.
  - Real-world: Config/log processors portable across platforms.
- **17. CMake and package management** — Targets, find_package and vcpkg/Conan basics.
  - Real-world: Reproducible builds for a multi-team native codebase.
- **18. Testing C++ (Catch2/GoogleTest) + TDD** — Unit tests for pure logic and Given/When/Then specs.
  - Real-world: A pricing engine whose refactors cannot drift silently.
- **19. Performance: profiling and optimisation** — perf/VTune, cache behaviour and measuring before optimising.
  - Real-world: A parser sped up 5x by fixing cache misses, not micro-tricks.
- **20. Security hardening** — Fuzzing parsers, _GLIBCXX assertions and OWASP C++ guidance.
  - Real-world: Network-facing C++ parsers surviving hostile input.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
