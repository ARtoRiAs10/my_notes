# Notes — C Practice

## Subtopics
- C toolchain: gcc/clang, warnings, sanitizers
- Compilation model and linking
- Types, qualifiers and integer promotions
- Pointers and memory
- Arrays, strings and bounds
- Control flow and functions
- Structs, unions and bitfields
- Dynamic allocation (malloc/free)
- Modular headers and opaque types
- File I/O and stdio vs POSIX
- Error handling conventions
- Preprocessor and macros pitfalls
- Makefile and CMake builds
- Testing C with Unity/CMocka + TDD
- Bit manipulation and flags
- Endianness and wire formats
- Makefiles? Memory safety and fuzzing
- Concurrency basics: pthread/atomics
- Valgrind and debugging with gdb
- Coding standards: MISRA-inspired rules

## Code example
See the `C-_` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- C toolchain: gcc/clang, warnings, sanitizers: Bugs caught at compile time instead of in production segfaults.
- Compilation model and linking: Multi-file projects that link without duplicate-symbol fights.
- Types, qualifiers and integer promotions: Protocol code where a uint8_t overflow corrupts a header.
- Pointers and memory: Embedded drivers where a dangling pointer bricks the device.
- Arrays, strings and bounds: Parsers surviving truncated network packets safely.

## 9. Hints & solutions (progressive — peek only when stuck)

<details><summary>💡 Hint 1 — the concept</summary>

C Practice
</details>

<details><summary>💡 Hint 2 — approach</summary>

1) Restate the task in one sentence. 2) Handle empty/boundary inputs first. 3) Write the smallest version using C Practice. 4) Run it, compare with the expected output in §4, then extend.
</details>

<details><summary>✅ Full solution</summary>

The complete worked solution is the lesson code file (`notes.md`) — run it and adapt it to your assignment variant. Real-world check: Indexed from its source repo.
</details>

