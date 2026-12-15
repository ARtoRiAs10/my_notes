# Odin Practice — essential notes

Repo topic: `odin` · 18 lessons · full lessons live in that repo.

## Topics
- **1. Odin setup and compiler workflow** — odin build/run, single-file programs and package layout.
  - Real-world: Scratch tools and game prototypes compiling in milliseconds.
- **2. Procedural core: values, types, constants** — No classes/OOP: data + procedures, explicit types everywhere.
  - Real-world: Engine code where state layout is obvious in the source.
- **3. Arrays, slices, strings and maps** — Slices as (ptr,len), fixed arrays and built-in maps.
  - Real-world: Asset loaders handing borrowed slices to renderers.
- **4. Pointers, references and soa/AoS** — Pointer arithmetic, references and struct-of-arrays layout.
  - Real-world: Particle systems laid out for SIMD cache efficiency.
- **5. Control flow and procedures** — defer discipline, labelled breaks and multiple returns.
  - Real-world: Allocators and parsers with guaranteed cleanup via defer.
- **6. Structs, unions and enums** — Tagged unions, bitsets and packed field layouts.
  - Real-world: Protocol buffers and window/event enums.
- **7. Ownership via allocators** — Context allocators, temp allocator and arena patterns — no GC.
  - Real-world: Frame arenas in a game loop freed wholesale each frame.
- **8. defer, when and compile-time behaviour** — Compile-time if (when ODIN_DEBUG) and constant evaluation.
  - Real-world: Debug-only instrumentation compiled out of release.
- **9. Packages, imports and #foreign** — Vendor packages, C interop via #foreign and @(link_name).
  - Real-world: Calling SDL/OpenGL directly without wrapper layers.
- **10. Testing with odin test** — Core:test runner and table-driven checks.
  - Real-world: CI on the command line without extra frameworks.
- **11.  #buildx and build modes** — Build flags, optimisation levels and debug/release variants.
  - Real-world: One codebase, fast iteration + shipping binaries.
- **12. SIMD basics: simd types** — Fixed-width SIMD vectors and lane operations.
  - Real-world: Physics/Audio kernels vectorised explicitly.
- **13. Metaprogramming: generics, #type** — Polymorphic procedures and compile-time type inspection.
  - Real-world: Generic containers spelled out at call sites.
- **14. Memory debugging patterns** — Tracking allocators, freeing discipline and valgrind crossover.
  - Real-world: Leak-free tools proved by tracking allocator reports.
- **15. Bindings survey: raylib/SDL** — Where the bindings live and how examples are structured.
  - Real-world: Windowed demos in an afternoon.
- **16. Performance measurement** — RDTSC/timing idioms and knowing loop costs.
  - Real-world: Hot loops tuned by measurement, not folklore.
- **17. Security/safety checklist** — Bounds checks in debug, explicit unsafe blocks audited.
  - Real-world: Parsers that reject malformed input instead of UB.
- **18. Capstone: HTTP log summariser** — CLI tool parsing logs with arenas and full tests.
  - Real-world: A production-shaped Odin utility end to end.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
