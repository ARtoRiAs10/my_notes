# Notes — Assembly Language Practice

## Subtopics
- CPU, registers and the fetch-decode cycle
- Machine code vs assembly vs assembler
- x86-64 calling conventions (SysV)
- Stack frames and prologues/epilogues
- Data movement and arithmetic instructions
- Control flow: cmp, conditional jumps, loops
- Functions, recursion and tail calls
- Arrays, pointers and addressing modes
- Strings and memory instructions
- Syscalls and Linux ABI
- Assembler flavours: GAS vs NASM
- Linking, sections and ELF layout
- Compiler output reading exercises
- Floating point: SSE basics
- Optimization and manual intrinsics survey
- Debugging: gdb disassembly and breakpoints
- Security: shellcode concepts (defensive)
- ARM64 preview
- Capstone: strlen + itoa in assembly with C tests

## Code example
See the `Assembly_lang` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- CPU, registers and the fetch-decode cycle: Reading any disassembly (crash dumps, malware triage) with comprehension.
- Machine code vs assembly vs assembler: Verifying what a compiler really emitted for a hot loop.
- x86-64 calling conventions (SysV): Writing functions C can call — and debugging ones it cannot.
- Stack frames and prologues/epilogues: Tracing crashes to the exact return address corruption.
- Data movement and arithmetic instructions: Hand-optimised kernels matching compiler output instruction-for-instruction.
