# Julia Practice — essential notes

Repo topic: `Julia-` · 18 lessons · full lessons live in that repo.

## Topics
- **1. Julia setup and Pkg environments** — Project/Manifest reproducibility and registries.
  - Real-world: Numerical results reproducible across machines and years.
- **2. Multiple dispatch mental model** — Functions dispatch on argument types; designing for it.
  - Real-world: Extensible scientific code where new array types just work.
- **3. Types and abstract hierarchies** — Abstract vs concrete types and type stability rules.
  - Real-world: Allocations disappearing when hot loops stay type-stable.
- **4. Control flow and comprehensions** — Loops are fast in Julia; writing them without fear.
  - Real-world: Monte Carlo loops at C speed without macros.
- **5. Arrays and broadcasting** — Dot broadcasting, views and avoiding allocations.
  - Real-world: Grid physics updates vectorised without temporaries.
- **6. Functions, closures and do-blocks** — First-class functions and performance pitfalls of closures.
  - Real-world: Callbacks in ODE solvers and optimisers.
- **7. Structs, mutability and fields** — Immutable structs, mutable state and field ordering for cache.
  - Real-world: Particle simulations with cache-friendly layouts.
- **8. Testing with Test.jl (TDD/BDD)** — Testsets, @test macros and Given/When/Then organisation.
  - Real-world: CI proving numerical kernels stay correct after refactors.
- **9. Metaprogramming: macros and expressions** — JuliaLim macros, quoting and hygiene basics.
  - Real-world: DSLs generating specialised kernels safely.
- **10. Performance: @inbounds, @simd, BenchmarkTools** — Measuring allocations before optimising anything.
  - Real-world: A 40x speedup found by removing one unstable inference.
- **11. DifferentialEquations and modelling** — SciML ecosystems survey and solver selection.
  - Real-world: Pharmacokinetic models fitted reproducibly.
- **12. DataFrames and data pipelines** — DataFrames.jl verbs and CSV/Parquet I/O.
  - Real-world: Genomics tables cleaned at interactive speed.
- **13. Plotting (Makie/Plots)** — Publication figures from the same script that computed them.
  - Real-world: Papers whose figures regenerate from raw data.
- **14. Parallelism: Threads and Distributed** — Thread pools, @spawn and data-race awareness.
  - Real-world: Ensemble runs using every core of a workstation.
- **15. GPU examples (conceptual)** — KERNELABSTRACTION/CUDA survey and transfer costs.
  - Real-world: When GPU pays off and when CPU is faster honestly.
- **16. Interoperability: PyCall/C/FFI** — Calling C/Fortran libraries (BLAS) and Python.
  - Real-world: Leveraging legacy scientific codes without rewrites.
- **17. Packaging a Julia package** — Compat bounds, docs and CI registration discipline.
  - Real-world: Utilities lab-mates install with Pkg.add.
- **18. Security and reproducibility checklist** — Pinned manifests, no data in git, seeded RNG.
  - Real-world: Auditable notebooks for regulated research.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
