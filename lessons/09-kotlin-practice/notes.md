# Kotlin Practice — essential notes

Repo topic: `Kotlin_practice` · 18 lessons · full lessons live in that repo.

## Topics
- **1. Kotlin setup: kotlinc, Gradle, JVM interop** — Project scaffolding and running Kotlin on the JVM/Android.
  - Real-world: Shared JVM services written once, tested in CI.
- **2. Null safety** — Nullable types, safe calls, Elvis and not-null assertions discipline.
  - Real-world: APIs where null crashes become compile errors.
- **3. Data classes, objects and sealed types** — DTOs with copy(), singletons and sealed hierarchies.
  - Real-world: Result-type modelling replacing exception-driven flow.
- **4. Functions, lambdas and higher-order functions** — First-class functions, inline functions and SAM conversions.
  - Real-world: Collection pipelines readable top-to-bottom.
- **5. Collections and sequences** — Lazy sequences for large lists and eager-vs-lazy choice.
  - Real-world: Reports over million-row exports without OOM.
- **6. Immutability and stdlib idioms** — val-first code, immutable collections and scope functions (let/apply).
  - Real-world: Domain logic pure enough to unit test without Android.
- **7. Classes, interfaces and delegation** — Primary constructors, delegation by keyword and open/final culture.
  - Real-world: Wrappers forwarding interfaces without boilerplate.
- **8. Generics and variance** — in/out projections and star projections.
  - Real-world: Type-safe repositories with covariance done right.
- **9. Coroutines basics** — suspend, scopes, dispatchers and structured concurrency.
  - Real-world: Non-blocking network calls from Android/UI code.
- **10. Flow and reactive streams** — Cold flows, collectors and combining streams.
  - Real-world: UI state streams surviving configuration changes.
- **11. Exceptions and error modelling** — try expressions, Result patterns and custom exceptions.
  - Real-world: Payment flows where errors are values, not crashes.
- **12. JSON with kotlinx.serialization** — Typed serialisation, polymorphism and schema discipline.
  - Real-world: API clients failing fast on malformed payloads.
- **13. Testing Kotlin: JUnit + MockK (TDD/BDD)** — Unit tests, fakes over mocks and Given/When/Then specs.
  - Real-world: CI gates for billing logic on the JVM.
- **14. Gradle builds and Android/KMP notes** — Version catalogs, multiplatform layout and publishing.
  - Real-world: One codebase for server and Android models.
- **15. Idioms and code style (ktlint)** — Official style, naming and avoiding Java-isms.
  - Real-world: Reviews focused on logic, not formatting debates.
- **16. Java interop pitfalls** — Platform types, @JvmStatic and nullability annotations.
  - Real-world: Calling legacy Java APIs without NPE surprises.
- **17. Performance on the JVM** — Allocation awareness, inline classes and measuring first.
  - Real-world: Hot paths in a news feed ranked by profiler data.
- **18. Security for Kotlin services** — Validation, secrets via env, OWASP mapping for JVM apps.
  - Real-world: Public APIs hardened the same way in any JVM language.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
