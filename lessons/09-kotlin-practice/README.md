# Notes — Kotlin Practice

## Subtopics
- Kotlin setup: kotlinc, Gradle, JVM interop
- Null safety
- Data classes, objects and sealed types
- Functions, lambdas and higher-order functions
- Collections and sequences
- Immutability and stdlib idioms
- Classes, interfaces and delegation
- Generics and variance
- Coroutines basics
- Flow and reactive streams
- Exceptions and error modelling
- JSON with kotlinx.serialization
- Testing Kotlin: JUnit + MockK (TDD/BDD)
- Gradle builds and Android/KMP notes
- Idioms and code style (ktlint)
- Java interop pitfalls
- Performance on the JVM
- Security for Kotlin services

## Code example
See the `Kotlin_practice` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- Kotlin setup: kotlinc, Gradle, JVM interop: Shared JVM services written once, tested in CI.
- Null safety: APIs where null crashes become compile errors.
- Data classes, objects and sealed types: Result-type modelling replacing exception-driven flow.
- Functions, lambdas and higher-order functions: Collection pipelines readable top-to-bottom.
- Collections and sequences: Reports over million-row exports without OOM.
