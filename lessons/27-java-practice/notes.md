# Java Practice — essential notes

Repo topic: `java_practice` · 20 lessons · full lessons live in that repo.

## Topics
- **1. JDK setup, jshell and compiling** — javac/java workflow, classpath, modules and running jars.
  - Real-world: Reproducible builds matched between laptop and CI.
- **2. Types, vars and primitives vs objects** — Primitives, boxing traps and var type inference rules.
  - Real-world: Money loops where Integer cache surprises are avoided.
- **3. Control flow and switch expressions** — Pattern-matching switch and exhaustive enums.
  - Real-world: State machines for order lifecycles with compiler-checked coverage.
- **4. Arrays, String and text blocks** — Immutability of String, concatenation costs and text blocks.
  - Real-world: Log-line formatting and SQL snippets built safely.
- **5. OOP: classes, records and encapsulation** — Records for DTOs, mutable classes for entities, invariant guards in constructors.
  - Real-world: API request/response models that cannot be constructed invalidly.
- **6. Inheritance, interfaces and polymorphism** — Interface-first design, default methods and composition over inheritance.
  - Real-world: Pluggable payment providers behind one contract.
- **7. Generics** — Bounded type parameters, wildcards and erasure awareness.
  - Real-world: Type-safe collections and utility libraries.
- **8. Collections framework** — List/Set/Map contracts, ordering, and choosing ArrayList vs LinkedList.
  - Real-world: Index-friendly data structures for a reporting engine.
- **9. Streams and lambdas** — Map/filter/reduce pipelines, collectors and lazy evaluation.
  - Real-world: Transforming CSV rows into aggregates in one readable pipeline.
- **10. Exceptions and try-with-resources** — Checked vs unchecked, custom exceptions and resource safety.
  - Real-world: File/DB code that always closes handles on failure.
- **11. File I/O and NIO.2** — Path/Files, buffered readers, atomic moves and watch services.
  - Real-world: Import jobs that rename partial files only after full success.
- **12. Concurrency essentials** — Threads, executors, synchronisation and avoiding race conditions.
  - Real-world: Background email dispatch without blocking request threads.
- **13. Maven/Gradle builds** — Dependencies, lifecycles, plugins and reproducible builds.
  - Real-world: Team builds that resolve identical versions everywhere.
- **14. JUnit 5 and TDD/BDD** — Assertions, parametrised tests, mocking with Mockito.
  - Real-world: Regression gates for pricing and permission rules.
- **15. JDBC and transactions** — Connections, prepared statements (injection-safe) and commit boundaries.
  - Real-world: Ledger writes that are atomic across accounts.
- **16. HTTP and JSON APIs** — HttpClient, Jackson databind and timeout/retry discipline.
  - Real-world: Integrating a shipping API with bounded retries.
- **17. Logging with SLF4J/Logback** — Structured logs, MDC correlation ids and redaction.
  - Real-world: Incident debugging from logs without leaking PII.
- **18. Security basics (OWASP)** — Input validation, password hashing, least-privilege and dependency scanning.
  - Real-world: Any Java service accepting user input.
- **19. Modern Java features** — Records, sealed classes, pattern matching, virtual threads awareness.
  - Real-world: Expressive domain models with compiler-enforced exhaustiveness.
- **20. Packaging and running fat jars** — Shade/maven-assembly, layered jars and container-friendly JVM flags.
  - Real-world: Docker images that start fast with predictable memory.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
