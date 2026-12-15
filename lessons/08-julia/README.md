# Notes — Julia Practice

## Subtopics
- Julia setup and Pkg environments
- Multiple dispatch mental model
- Types and abstract hierarchies
- Control flow and comprehensions
- Arrays and broadcasting
- Functions, closures and do-blocks
- Structs, mutability and fields
- Testing with Test.jl (TDD/BDD)
- Metaprogramming: macros and expressions
- Performance: @inbounds, @simd, BenchmarkTools
- DifferentialEquations and modelling
- DataFrames and data pipelines
- Plotting (Makie/Plots)
- Parallelism: Threads and Distributed
- GPU examples (conceptual)
- Interoperability: PyCall/C/FFI
- Packaging a Julia package
- Security and reproducibility checklist

## Code example
See the `Julia-` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- Julia setup and Pkg environments: Numerical results reproducible across machines and years.
- Multiple dispatch mental model: Extensible scientific code where new array types just work.
- Types and abstract hierarchies: Allocations disappearing when hot loops stay type-stable.
- Control flow and comprehensions: Monte Carlo loops at C speed without macros.
- Arrays and broadcasting: Grid physics updates vectorised without temporaries.

## 9. Hints & solutions (progressive — peek only when stuck)

<details><summary>💡 Hint 1 — the concept</summary>

Julia Practice
</details>

<details><summary>💡 Hint 2 — approach</summary>

1) Restate the task in one sentence. 2) Handle empty/boundary inputs first. 3) Write the smallest version using Julia Practice. 4) Run it, compare with the expected output in §4, then extend.
</details>

<details><summary>✅ Full solution</summary>

The complete worked solution is the lesson code file (`notes.md`) — run it and adapt it to your assignment variant. Real-world check: Indexed from its source repo.
</details>

