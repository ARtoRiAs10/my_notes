# Scala Practice — essential notes

Repo topic: `Scala` · 16 lessons · full lessons live in that repo.

## Topics
- **1. Scala 3 setup: sbt/mill, dotty** — Build tooling, -Werror discipline and REPL-driven exploration.
  - Real-world: Teams standardised on one reproducible build.
- **2. Values, types and inference** — val-first immutability and type inference boundaries.
  - Real-world: Codebases where mutation is the explicit exception.
- **3. Case classes, enums and pattern matching** — Algebraic modelling and exhaustive matches with the compiler's help.
  - Real-world: Domain states that cannot be constructed invalidly.
- **4. Collections and for-comprehensions** — Immutable collections, views and comprehension desugaring.
  - Real-world: ETL transforms readable as pipelines with error handling.
- **5. Functions, higher-order functions and closures** — First-class functions and currying trade-offs in Scala 3.
  - Real-world: Combinators building DSLs for configuration.
- **6. Traits, mixing and the cake pattern** — Stackable traits, self-types and DI without frameworks.
  - Real-world: Pluggable behaviours composed per deployment.
- **7. Generics, variance and bounds** — Covariance in collections and evidence parameters.
  - Real-world: Reusable libraries correct for subtypes.
- **8. Implicits and given instances (Scala 3)** — Typeclass derivation and given/using discipline.
  - Real-world: JSON codecs derived automatically and type-safely.
- **9. Error handling: Either, Try, Option** — Railway-oriented pipelines instead of exception soup.
  - Real-world: Payment flows where every failure path is explicit.
- **10. Futures, Await and concurrency** — Non-blocking composition and timeouts everywhere.
  - Real-world: Services fan-out calls without thread starvation.
- **11. Testing ScalaTest with TDD/BDD** — FunSpec/FlatSpec BDD style and property tests (ScalaCheck).
  - Real-world: Specifications reviewers read as documentation.
- **12. sbt builds and plugins** — Resolvers, cross-building and publishing discipline.
  - Real-world: Libraries published to Maven Central cleanly.
- **13. Cats/ZIO awareness** — Effect systems survey: where they pay off and where they cost.
  - Real-world: Choosing an effect stack for a new service honestly.
- **14. Performance: allocation and tail recursion** — @tailrec, views/streams and measuring with JMH.
  - Real-world: Hot loops in a stream processor profiled before tuning.
- **15. Interop with Java** — SAM, collections converters and null boundaries.
  - Real-world: Incremental adoption in a Java estate.
- **16. Security for JVM services** — Validation, secrets, dependency scanning (OWASP).
  - Real-world: APIs hardened to the same bar as any JVM service.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
