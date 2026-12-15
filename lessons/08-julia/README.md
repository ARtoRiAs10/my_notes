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
