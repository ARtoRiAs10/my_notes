# Assembly Language Practice — essential notes

Repo topic: `Assembly_lang` · 19 lessons · full lessons live in that repo.

## Topics
- **1. CPU, registers and the fetch-decode cycle** — General-purpose registers, RIP, flags and how instructions execute.
  - Real-world: Reading any disassembly (crash dumps, malware triage) with comprehension.
- **2. Machine code vs assembly vs assembler** — Mnemonics assembled to bytes; objdump/readelf inspection.
  - Real-world: Verifying what a compiler really emitted for a hot loop.
- **3. x86-64 calling conventions (SysV)** — Arguments, return values, caller/callee-saved registers and stack discipline.
  - Real-world: Writing functions C can call — and debugging ones it cannot.
- **4. Stack frames and prologues/epilogues** — push rbp; mov rbp,rsp patterns and red zone rules.
  - Real-world: Tracing crashes to the exact return address corruption.
- **5. Data movement and arithmetic instructions** — mov/lea differences, sign extension and flag-setting ALU ops.
  - Real-world: Hand-optimised kernels matching compiler output instruction-for-instruction.
- **6. Control flow: cmp, conditional jumps, loops** — Flags (ZF/SF/CF/OF) driving jae/jl/je families and loop idioms.
  - Real-world: Reversing a licence check or a game anti-cheat logic path.
- **7. Functions, recursion and tail calls** — Call/ret mechanics and when tail calls save stack.
  - Real-world: Stack-overflow diagnosis in deeply recursive parsers.
- **8. Arrays, pointers and addressing modes** — Base+index*scale addressing and pointer-chasing patterns.
  - Real-world: Reading std::vector internals inside a stripped binary.
- **9. Strings and memory instructions** — rep movsb/stosb, string ops and alignment rules.
  - Real-world: Memcopy implementations and buffer-overflow mechanics (defensive).
- **10. Syscalls and Linux ABI** — syscall instruction, rax numbers, and int 0x80 legacy interfaces.
  - Real-world: Writing freestanding programs with no libc at all.
- **11. Assembler flavours: GAS vs NASM** — AT&T vs Intel syntax and choosing per project.
  - Real-world: Reading distro sources and your own toolchain output interchangeably.
- **12. Linking, sections and ELF layout** — .text/.data/.bss, relocations and ld script basics.
  - Real-world: Understanding why a symbol is undefined at link time, instantly.
- **13. Compiler output reading exercises** — -O0 vs -O2 disassembly of the same C function.
  - Real-world: Knowing when to trust the compiler and when it pessimises.
- **14. Floating point: SSE basics** — movss/movaps, scalar vs packed and ABI passing rules.
  - Real-world: Vector kernels and ABI-boundary float bugs.
- **15. Optimization and manual intrinsics survey** — Auto-vectoriser limits and hand-written SIMD assembly cases.
  - Real-world: Hot codecs where asm still wins — done safely.
- **16. Debugging: gdb disassembly and breakpoints** — break at addresses, stepi, examining registers/memory live.
  - Real-world: Post-mortem of a production segfault from a core dump.
- **17. Security: shellcode concepts (defensive)** — How exploits abuse stacks — and mitigations (NX, PIE, canaries, CET).
  - Real-world: Hardening builds and incident response for memory-corruption bugs.
- **18. ARM64 preview** — AArch64 registers (x0-x30), calling convention contrasts.
  - Real-world: Raspberry Pi / Apple-Silicon firmware and driver reading.
- **19. Capstone: strlen + itoa in assembly with C tests** — Hand-written routines linked into a C test harness, sanitizer-checked.
  - Real-world: Proof the learning is real: working asm, tested from C.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
