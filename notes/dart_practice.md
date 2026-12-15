# Dart Practice — essential notes

Repo topic: `dart_practice` · 17 lessons · full lessons live in that repo.

## Topics
- **1. Dart SDK, pub and analysis options** — dart analyze, sound null safety and package management.
  - Real-world: Teams shipping warning-clean Dart packages.
- **2. Types, inference and final/const** — Type inference, const canonicalisation and final bindings.
  - Real-world: UI code where rebuilds stay predictable.
- **3. Null safety deep dive** — Late, flow analysis promotions and ?./?? idioms.
  - Real-world: Eliminating a whole class of runtime NPEs at compile time.
- **4. Functions, closures and typedefs** — First-class functions, tear-offs and function types.
  - Real-world: Callback wiring in Flutter-free Dart services.
- **5. Collections: lists, maps, sets** — Spread, collection-if/for and unmodifiable views.
  - Real-world: Transforming API JSON into typed domain lists.
- **6. Classes, mixins and extensions** — Composition via mixins and extension methods on core types.
  - Real-world: Shared helpers without polluting global scopes.
- **7. Generics and variance** — Bounded generics and covariance rules in Dart.
  - Real-world: Reusable repository interfaces over many entity types.
- **8. Async: Futures, Streams, async/await** — Error propagation, zones and stream controllers.
  - Real-world: A CLI streaming log lines with back-pressure.
- **9. Isolates and concurrency** — Message passing between isolates, no shared memory.
  - Real-world: Image/JSON processing off the main isolate.
- **10. Error handling and zones** — try/catch, StackTrace and zone-based error boundaries.
  - Real-world: Crash reporting that preserves full context.
- **11. Records, patterns and sealed classes (Dart 3)** — Pattern matching, switch expressions and exhaustive exhaustiveness.
  - Real-world: State modelling where impossible states do not compile.
- **12. Testing Dart (test package, TDD/BDD)** — Unit tests, fake async and Given/When/Then specs.
  - Real-world: CI proof for business rules before UI work begins.
- **13. JSON and serialisation** — Manual mapping vs build_runner codegen trade-offs.
  - Real-world: API clients versioned against backend schemas.
- **14. Packages and pub publishing** — Analysis options, docs and versioning discipline.
  - Real-world: Libraries other Dart teams depend on.
- **15. Dart for CLI and server (shelf basics)** — Argument parsing, exit codes and server entry points.
  - Real-world: Internal automation tools operators trust.
- **16. Performance and profiling** — Allocation hotspots, const widgets mindset (logic side).
  - Real-world: Batch jobs that finish in minutes, not hours.
- **17. Security checklist for Dart** — Input validation, secrets never in client code, OWASP mapping.
  - Real-world: SDKs that cannot leak keys into shipped apps.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
