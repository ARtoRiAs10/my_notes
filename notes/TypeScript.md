# TypeScript Practice — essential notes

Repo topic: `TypeScript` · 18 lessons · full lessons live in that repo.

## Topics
- **1. TypeScript setup and tsconfig** — strict mode, compiler options and project references.
  - Real-world: Catching null bugs at compile time across a team repo.
- **2. Primitives, inference and annotation** — Letting the compiler infer, annotating public APIs explicitly.
  - Real-world: Library APIs whose consumers get correct autocomplete.
- **3. Interfaces vs type aliases** — Structural typing, declaration merging and choosing object shapes.
  - Real-world: API contracts shared between frontend and backend.
- **4. Union, intersection and literal types** — Discriminated unions for state machines and exhaustive handling.
  - Real-world: Redux-style action types that cannot be malformed at runtime.
- **5. Generics** — Type parameters, constraints and reusable typed utilities.
  - Real-world: Type-safe event emitters and API clients.
- **6. Narrowing and type guards** — typeof/instanceof/custom guards and assertion functions.
  - Real-world: Runtime validation boundaries where server data meets typed code.
- **7. Enums, const objects and satisfies** — Numeric/string enums, as-const maps and the satisfies operator.
  - Real-world: Configuration tables that stay exhaustive when keys are added.
- **8. Utility types** — Partial, Pick, Omit, Record, ReturnType and mapped types.
  - Real-world: DTOs derived from domain models without duplication.
- **9. Advanced mapped/conditional types** — Template literal types and recursive mapped types.
  - Real-world: Typed CSS-in-JS props and route parameter extraction.
- **10. Classes, access and parameter properties** — Visibility modifiers, abstract classes and DI-friendly design.
  - Real-world: Angular-style services with testable dependencies.
- **11. Decorators and metadata (legacy/experimental)** — How frameworks use decorators — and their runtime cost.
  - Real-world: NestJS-style controllers with route metadata.
- **12. Modules, namespaces and declarations** — ESM, .d.ts authoring and DefinitelyTyped consumption.
  - Real-world: Typing an untyped npm dependency correctly.
- **13. Strict mode deep dive** — noUncheckedIndexedAccess, exactOptionalPropertyTypes and strictNullChecks.
  - Real-world: Eliminating undefined-index bugs in payment code paths.
- **14. Testing TypeScript** — Vitest with types, type-level tests (expectTypeOf) and mocking typed APIs.
  - Real-world: Catching a breaking API type change in CI before merge.
- **15. Discriminated unions in practice** — Redux actions, API result types and exhaustive switches with never.
  - Real-world: Result<T,E> pipelines replacing throw-into-unknown control flow.
- **16. Type-safe API clients** — From OpenAPI schemas to typed fetch wrappers and runtime parsers (zod).
  - Real-world: A frontend that cannot call an endpoint with the wrong shape.
- **17. Migrating JS to TS incrementally** — allowJs, JSDoc types and strangler-fig migration per module.
  - Real-world: Modernising a legacy checkout without a big-bang rewrite.
- **18. Performance and DX** — Incremental builds, project references and editor latency.
  - Real-world: Monorepo type-checks in seconds instead of minutes.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
