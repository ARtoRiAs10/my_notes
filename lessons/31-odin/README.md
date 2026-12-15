# Notes — Odin Practice

## Subtopics
- Odin setup and compiler workflow
- Procedural core: values, types, constants
- Arrays, slices, strings and maps
- Pointers, references and soa/AoS
- Control flow and procedures
- Structs, unions and enums
- Ownership via allocators
- defer, when and compile-time behaviour
- Packages, imports and #foreign
- Testing with odin test
-  #buildx and build modes
- SIMD basics: simd types
- Metaprogramming: generics, #type
- Memory debugging patterns
- Bindings survey: raylib/SDL
- Performance measurement
- Security/safety checklist
- Capstone: HTTP log summariser

## Code example
See the `odin` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- Odin setup and compiler workflow: Scratch tools and game prototypes compiling in milliseconds.
- Procedural core: values, types, constants: Engine code where state layout is obvious in the source.
- Arrays, slices, strings and maps: Asset loaders handing borrowed slices to renderers.
- Pointers, references and soa/AoS: Particle systems laid out for SIMD cache efficiency.
- Control flow and procedures: Allocators and parsers with guaranteed cleanup via defer.

## 9. Hints & solutions (progressive — peek only when stuck)

<details><summary>💡 Hint 1 — the concept</summary>

Odin Practice
</details>

<details><summary>💡 Hint 2 — approach</summary>

1) Restate the task in one sentence. 2) Handle empty/boundary inputs first. 3) Write the smallest version using Odin Practice. 4) Run it, compare with the expected output in §4, then extend.
</details>

<details><summary>✅ Full solution</summary>

The complete worked solution is the lesson code file (`notes.md`) — run it and adapt it to your assignment variant. Real-world check: Indexed from its source repo.
</details>

