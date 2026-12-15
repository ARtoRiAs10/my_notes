# C Practice — essential notes

Repo topic: `C-_` · 20 lessons · full lessons live in that repo.

## Topics
- **1. C toolchain: gcc/clang, warnings, sanitizers** — -Wall -Wextra -Werror discipline and sanitizer builds in CI.
  - Real-world: Bugs caught at compile time instead of in production segfaults.
- **2. Compilation model and linking** — Translation units, headers, static vs dynamic linking and symbols.
  - Real-world: Multi-file projects that link without duplicate-symbol fights.
- **3. Types, qualifiers and integer promotions** — sizeof, signedness, promotion traps and fixed-width types.
  - Real-world: Protocol code where a uint8_t overflow corrupts a header.
- **4. Pointers and memory** — Stack/heap, ownership conventions and dangling-pointer rules.
  - Real-world: Embedded drivers where a dangling pointer bricks the device.
- **5. Arrays, strings and bounds** — NUL termination, strncpy traps and length-prefixed buffers.
  - Real-world: Parsers surviving truncated network packets safely.
- **6. Control flow and functions** — Guard clauses, function prototypes and consistent style.
  - Real-world: Readable firmware logic auditable by reviewers.
- **7. Structs, unions and bitfields** — Layout/padding, packed wire formats and type punning cautions.
  - Real-world: Binary protocol structs matching the on-wire format exactly.
- **8. Dynamic allocation (malloc/free)** — Failure checks, calloc/realloc idioms and valgrind-clean code.
  - Real-world: A*_small allocator in an embedded logger without leaks.
- **9. Modular headers and opaque types** — Accessors hiding layout, include guards and clean public APIs.
  - Real-world: Libraries whose internals can change without breaking clients.
- **10. File I/O and stdio vs POSIX** — Buffered stdio, binary mode and short-read handling.
  - Real-world: Log writers flushing correctly on crash paths.
- **11. Error handling conventions** — Return codes, errno and assert usage in production vs debug.
  - Real-world: Kernel-style drivers failing loudly and safely.
- **12. Preprocessor and macros pitfalls** — Macro hygiene, #include discipline and _Static_assert.
  - Real-world: Build variants for debug/release without surprise expansions.
- **13. Makefile and CMake builds** — Pattern rules, dependencies and reproducible native builds.
  - Real-world: CI that rebuilds firmware identically every commit.
- **14. Testing C with Unity/CMocka + TDD** — Unit tests on host with mocked hardware layers.
  - Real-world: Driver logic verified without physical boards.
- **15. Bit manipulation and flags** — Masks, shifts and register programming patterns.
  - Real-world: MQTT/Modbus flag handling and hardware registers.
- **16. Endianness and wire formats** — htonl/ntohl, packing and portable serialisation.
  - Real-world: Network protocols interoperating between x86 and ARM.
- **17. Makefiles? Memory safety and fuzzing** — ASan/UBSan fuzz harnesses for parsers (libFuzzer basics).
  - Real-world: Internet-facing C parsers proven against hostile bytes.
- **18. Concurrency basics: pthread/atomics** — Thread creation, joining and data-race avoidance.
  - Real-world: Background sensor readers in a gateway process.
- **19. Valgrind and debugging with gdb** — Memory-error hunting and breakpoint-driven investigation.
  - Real-world: Hunting a use-after-free that only appears under load.
- **20. Coding standards: MISRA-inspired rules** — Subset rules, reviews and static analysis (clang-tidy).
  - Real-world: Safety-adjacent firmware a reviewer can certify.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
