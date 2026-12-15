# Top 50 Interview Questions — My Notes — Practice Knowledge Hub
> Actual interview-style questions with answers, built from this repo's own lessons. Code questions embed the real lesson code. Use the rapid-fire table at the end for last-day revision.
## How to revise with this file
1. **Cover the answer**, say yours out loud, then compare — speaking is the point.
2. **Code questions:** type the solution from memory before peeking.
3. **Scenario questions:** always answer reproduce → isolate → guard → test.
4. Revisit missed questions at +1 day, +3 days, +7 days (7-day plan at the end).
## Concept — Assembly Language Practice

### Q1. What is Assembly Language Practice, and when do you reach for it?

**Answer:** Assembly Language Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'Assembly Language Practice' → Indexed from its source repo
## Code — Assembly Language Practice

### Q2. Write and explain code demonstrating Assembly Language Practice. What does it output and why?

**Answer:** Assembly Language Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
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
- **6. Control flow: cmp, conditional jumps, loops** — Flags (ZF/SF/CF/OF) driving jae/jl/je fam
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Assembly Language Practice

### Q3. You're using Assembly Language Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Assembly Language Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Big Data Frameworks Practice

### Q4. What is Big Data Frameworks Practice, and when do you reach for it?

**Answer:** Big Data Frameworks Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'Big Data Frameworks Practice' → Indexed from its source repo
## Code — Big Data Frameworks Practice

### Q5. Write and explain code demonstrating Big Data Frameworks Practice. What does it output and why?

**Answer:** Big Data Frameworks Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# Big Data Frameworks Practice — essential notes

Repo topic: `Big_data` · 16 lessons · full lessons live in that repo.

## Topics
- **1. Amazon Redshift** — Cloud OLAP warehouse with distribution/sort keys and spectrum federation.
  - Real-world: BI dashboards over nightly loads with query concurrency controls.
- **2. Apache Airflow** — DAG-based workflow orchestration with sensors, retries and SLAs.
  - Real-world: Nightly finance loads with alerting when source files arrive late.
- **3. Apache Beam** — Unified batch/stream portable programming model (Dataflow/Flink/Spark runners).
  - Real-world: One pipeline definition running on-prem today and cloud tomorrow.
- **4. Apache Flink** — Low-latency stateful stream processing with watermarks and checkpoints.
  - Real-world: Fraud rules evaluated per-transaction in under a second with late-data handling.
- **5. Apache Hadoop (HDFS/YARN)** — Distributed storage + MapReduce lineage; the substrate Spark/Flink still compare against.
  - Real-world: Storing petabyte raw archives cheaply with replication and locality-aware jobs.
- **6. Apache Hive** — SQL warehouse layer, metastore and Apache ORC/Parquet ecosystem.
  - Real-world: Analyst
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Big Data Frameworks Practice

### Q6. You're using Big Data Frameworks Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Big Data Frameworks Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — C Practice

### Q7. What is C Practice, and when do you reach for it?

**Answer:** C Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'C Practice' → Indexed from its source repo
## Code — C Practice

### Q8. Write and explain code demonstrating C Practice. What does it output and why?

**Answer:** C Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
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
- **7. Structs, unions and b
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — C Practice

### Q9. You're using C Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** C Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Docker Practice

### Q10. What is Docker Practice, and when do you reach for it?

**Answer:** Docker Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'Docker Practice' → Indexed from its source repo
## Code — Docker Practice

### Q11. Write and explain code demonstrating Docker Practice. What does it output and why?

**Answer:** Docker Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# Docker Practice — essential notes

Repo topic: `Docker_practice` · 17 lessons · full lessons live in that repo.

## Topics
- **1. Containers vs VMs mental model** — Namespaces/cgroups, isolation limits and image layers.
  - Real-world: Explaining to ops why a container is not a tiny VM.
- **2. Dockerfile authoring best practices** — Layer caching order, .dockerignore and pinned bases.
  - Real-world: Images that rebuild in seconds and scan clean.
- **3. Multi-stage builds** — Builder vs runtime stages and distroless options.
  - Real-world: A 900MB dev image shipping as 80MB in production.
- **4. BuildKit and layer caching** — Cache mounts, BuildKit frontends and cache-busting awareness.
  - Real-world: CI builds reusing layers across jobs safely.
- **5. Running and inspecting containers** — docker run flags, exec/logs/stats and exit-code discipline.
  - Real-world: Debugging a crashed container from logs and inspect output.
- **6. Volumes and bind mounts** — Named volumes, persistence and permission pitfalls.
  - Real-world: Databases surviving container replacement intact.
- **7. Networking: bridge, host, custom networks** — Ports, DNS by container name and network isolation.
 
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Docker Practice

### Q12. You're using Docker Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Docker Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Framer Motion Practice

### Q13. What is Framer Motion Practice, and when do you reach for it?

**Answer:** Framer Motion Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'Framer Motion Practice' → Indexed from its source repo
## Code — Framer Motion Practice

### Q14. Write and explain code demonstrating Framer Motion Practice. What does it output and why?

**Answer:** Framer Motion Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# Framer Motion Practice — essential notes

Repo topic: `Framer-motion_Practice` · 15 lessons · full lessons live in that repo.

## Topics
- **1. Framer Motion install and core API** — motion components, animate/initial/exit props and variants.
  - Real-world: Page transitions that explain navigation instead of shocking users.
- **2. Animation props: transform and opacity** — Animating only compositor-friendly properties to keep 60fps.
  - Real-world: Cards sliding/fading without layout thrash on mobile.
- **3. Variants and staggered orchestrations** — Variant labels propagating through trees and staggerChildren timing.
  - Real-world: List items entering in sequence in a results-first search UI.
- **4. Gestures: hover, tap, focus, drag** — whileHover/whileTap feedback and drag constraints with momentum.
  - Real-world: Drag-to-reorder kanban columns with drop previews.
- **5. Layout animations and layoutId** — Shared-element transitions and FLIP layout shifts.
  - Real-world: Filter tabs where the underline glides between options.
- **6. AnimatePresence and exit animations** — Unmount choreography for modals, toasts and route changes.
  - Real-world: Deleting a cart row animates o
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Framer Motion Practice

### Q15. You're using Framer Motion Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Framer Motion Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Go System Design Practice

### Q16. What is Go System Design Practice, and when do you reach for it?

**Answer:** Go System Design Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'Go System Design Practice' → Indexed from its source repo
## Code — Go System Design Practice

### Q17. Write and explain code demonstrating Go System Design Practice. What does it output and why?

**Answer:** Go System Design Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# Go System Design Practice — essential notes

Repo topic: `Go_system_design_practice` · 20 lessons · full lessons live in that repo.

## Topics
- **1. Clarifying requirements and estimation** — Functional vs non-functional requirements, back-of-envelope QPS/storage math.
  - Real-world: Interview and design-doc sessions scoped before any box is drawn.
- **2. API and data model design** — Resource modelling, pagination, idempotency keys and schema evolution.
  - Real-world: APIs versioned for years without breaking mobile clients.
- **3. Scaling reads: caching layers** — Cache-aside patterns, TTLs, stampede protection and CDN placement.
  - Real-world: Product pages served in 40ms from edge cache during a sale.
- **4. Scaling writes: sharding and partitioning** — Shard keys, hot partitions and to avoid/mitigate them.
  - Real-world: A chat service writing 1M msg/min across shards evenly.
- **5. Load balancing and stateless tiers** — L4/L7 balancing, health checks and connection draining.
  - Real-world: Deployments with zero dropped connections.
- **6. Databases: SQL vs NoSQL selection** — Consistency needs, access patterns dictating store choice.
  - Real-world: Ledger (SQL) vs se
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Go System Design Practice

### Q18. You're using Go System Design Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Go System Design Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Java DSA Practice

### Q19. What is Java DSA Practice, and when do you reach for it?

**Answer:** Java DSA Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'Java DSA Practice' → Indexed from its source repo
## Code — Java DSA Practice

### Q20. Write and explain code demonstrating Java DSA Practice. What does it output and why?

**Answer:** Java DSA Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# Java DSA Practice — essential notes

Repo topic: `Java_dsa` · 20 lessons · full lessons live in that repo.

## Topics
- **1. Big-O notation and complexity analysis** — Measuring growth, best/worst/average cases, and proving an algorithm fits its latency budget.
  - Real-world: Choosing between O(n log n) sort and O(n) hash-count for a 10M-row analytics job.
- **2. Arrays and strings** — Two pointers, sliding window, prefix sums and in-place manipulation.
  - Real-world: Streaming log parsers and text search in support-ticket triage.
- **3. Hashing: maps, sets and counting** — Hash collisions, load factor, frequency maps and dedup patterns.
  - Real-world: Session stores, caches and plagiarism/duplicate detection.
- **4. Linked lists** — Singly/doubly linked traversal, reversal, cycle detection (Floyd).
  - Real-world: LRU caches and undo stacks where O(1) splice beats array shifts.
- **5. Stacks and queues** — LIFO/FIFO semantics, monotonic stacks, deque-based structures.
  - Real-world: Expression parsers, BFS frontiers and rate limiters.
- **6. Recursion and backtracking** — Base cases, call-stack reasoning, pruning search trees.
  - Real-world: Sudoku/config solvers, route pla
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Java DSA Practice

### Q21. You're using Java DSA Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Java DSA Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Julia Practice

### Q22. What is Julia Practice, and when do you reach for it?

**Answer:** Julia Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'Julia Practice' → Indexed from its source repo
## Code — Julia Practice

### Q23. Write and explain code demonstrating Julia Practice. What does it output and why?

**Answer:** Julia Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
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
- **7. Structs, mutability and fields** — Immutable structs, mutable state and field ordering for cache
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Julia Practice

### Q24. You're using Julia Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Julia Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Kotlin Practice

### Q25. What is Kotlin Practice, and when do you reach for it?

**Answer:** Kotlin Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'Kotlin Practice' → Indexed from its source repo
## Code — Kotlin Practice

### Q26. Write and explain code demonstrating Kotlin Practice. What does it output and why?

**Answer:** Kotlin Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# Kotlin Practice — essential notes

Repo topic: `Kotlin_practice` · 18 lessons · full lessons live in that repo.

## Topics
- **1. Kotlin setup: kotlinc, Gradle, JVM interop** — Project scaffolding and running Kotlin on the JVM/Android.
  - Real-world: Shared JVM services written once, tested in CI.
- **2. Null safety** — Nullable types, safe calls, Elvis and not-null assertions discipline.
  - Real-world: APIs where null crashes become compile errors.
- **3. Data classes, objects and sealed types** — DTOs with copy(), singletons and sealed hierarchies.
  - Real-world: Result-type modelling replacing exception-driven flow.
- **4. Functions, lambdas and higher-order functions** — First-class functions, inline functions and SAM conversions.
  - Real-world: Collection pipelines readable top-to-bottom.
- **5. Collections and sequences** — Lazy sequences for large lists and eager-vs-lazy choice.
  - Real-world: Reports over million-row exports without OOM.
- **6. Immutability and stdlib idioms** — val-first code, immutable collections and scope functions (let/apply).
  - Real-world: Domain logic pure enough to unit test without Android.
- **7. Classes, interfaces and delegation** — Pri
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Kotlin Practice

### Q27. You're using Kotlin Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Kotlin Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Kubernetes Practice

### Q28. What is Kubernetes Practice, and when do you reach for it?

**Answer:** Kubernetes Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'Kubernetes Practice' → Indexed from its source repo
## Code — Kubernetes Practice

### Q29. Write and explain code demonstrating Kubernetes Practice. What does it output and why?

**Answer:** Kubernetes Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# Kubernetes Practice — essential notes

Repo topic: `Kubernetes-Practice` · 18 lessons · full lessons live in that repo.

## Topics
- **1. Kubernetes objects and declarative model** — Pods, Deployments, Services and apply-by-YAML discipline.
  - Real-world: Clusters reconciled to desired state, not hand-tweaked snowflakes.
- **2. Pods, containers and probes** — Liveness/readiness/startup probes and termination grace.
  - Real-world: Bad deploys detected and rolled back automatically.
- **3. Deployments, ReplicaSets, rollouts** — Rolling updates, surge/unavailable budgets and rollback.
  - Real-world: Zero-downtime releases at 3pm on a Tuesday.
- **4. Services and discovery** — ClusterIP/NodePort/LoadBalancer and headless services.
  - Real-world: Services reached by stable DNS names across pod churn.
- **5. Ingress and gateways** — Path/TLS routing, ingress controllers survey.
  - Real-world: One public entrypoint with per-app TLS and rate limits.
- **6. ConfigMaps, Secrets, env injection** — External-secrets patterns and never baking secrets into images.
  - Real-world: Credential rotation without rebuilding images.
- **7. Namespaces, quotas and RBAC** — Least-privilege service a
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Kubernetes Practice

### Q30. You're using Kubernetes Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Kubernetes Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — LLM From Scratch

### Q31. What is LLM From Scratch, and when do you reach for it?

**Answer:** LLM From Scratch In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'LLM From Scratch' → Indexed from its source repo
## Code — LLM From Scratch

### Q32. Write and explain code demonstrating LLM From Scratch. What does it output and why?

**Answer:** LLM From Scratch Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# LLM From Scratch — essential notes

Repo topic: `LLM_from_Scratch` · 16 lessons · full lessons live in that repo.

## Topics
- **1. Foundations: tokens, embeddings, probability** — Tokenisation trade-offs (BPE), embedding geometry and why next-token prediction works.
  - Real-world: Search ranking and autocomplete engines built on the same maths.
- **2. Attention from scratch** — Scaled dot-product attention, multi-head splitting and causal masking in pure Python.
  - Real-world: Reading any transformer paper/code without black-box fear.
- **3. Positional encoding and RoPE** — Sinusoidal vs rotary embeddings and length extrapolation behaviour.
  - Real-world: Long-context features customers actually notice.
- **4. The transformer block** — Residual streams, LayerNorm placement and MLP blocks assembled end to end.
  - Real-world: Debugging a production model's layer-by-layer behaviour.
- **5. Training a tiny language model** — Char/word-level n-gram + tiny transformer training on CPU with a real loss curve.
  - Real-world: A demo model trainable on a laptop that still generates text.
- **6. Optimisation: Adam, schedules, clipping** — Why AdamW + warmup + clipping stabilise LM trai
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — LLM From Scratch

### Q33. You're using LLM From Scratch in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** LLM From Scratch Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — PySide6 GUI Practice

### Q34. What is PySide6 GUI Practice, and when do you reach for it?

**Answer:** PySide6 GUI Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'PySide6 GUI Practice' → Indexed from its source repo
## Code — PySide6 GUI Practice

### Q35. Write and explain code demonstrating PySide6 GUI Practice. What does it output and why?

**Answer:** PySide6 GUI Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# PySide6 GUI Practice — essential notes

Repo topic: `Python-PySide6-GUI-Practice` · 16 lessons · full lessons live in that repo.

## Topics
- **1. PySide6 setup and Qt Designer workflow** — uic .ui files vs code-built UIs, and pyside6-uic generation.
  - Real-world: Desktop admin tools maintained by non-Qt specialists.
- **2. QApplication lifecycle and event loop** — App creation, exec(), signals/slots and clean shutdown.
  - Real-world: A kiosk app that exits without zombie processes.
- **3. Widgets: layouts and sizing policies** — QVBox/HBox/Grid layouts, stretch factors and HiDPI scaling.
  - Real-world: Windows that resize gracefully from phone-sized to 4K.
- **4. Buttons, inputs and forms** — QLineEdit validation, QValidator and form error display.
  - Real-world: Data-entry screens rejecting bad values before submit.
- **5. Signals and slots (Qt style)** — connect/disconnect, lambda slots and queued connections.
  - Real-world: Wiring a button to a background save without blocking UI.
- **6. Model/View architecture** — QAbstractListModel and QTableView for large data.
  - Real-world: A 100k-row grid scrolling smoothly instead of a frozen QListWidget.
- **7.  QPixmap/QImage 
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — PySide6 GUI Practice

### Q36. You're using PySide6 GUI Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** PySide6 GUI Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — R Practice

### Q37. What is R Practice, and when do you reach for it?

**Answer:** R Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'R Practice' → Indexed from its source repo
## Code — R Practice

### Q38. Write and explain code demonstrating R Practice. What does it output and why?

**Answer:** R Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# R Practice — essential notes

Repo topic: `R-` · 20 lessons · full lessons live in that repo.

## Topics
- **1. R setup: RStudio, renv and CRAN** — Reproducible environments with renv lockfiles and project layout.
  - Real-world: Analyses a reviewer can re-run a year later byte-identically.
- **2. Vectors, types and recycling rules** — Atomic vectors, NA semantics and recycling surprises.
  - Real-world: Data cleaning where recycling bugs silently duplicate rows.
- **3. Data frames and tibbles** — tibble printing, tribbles for tests and column typing.
  - Real-world: Publication tables generated from analysis frames directly.
- **4. dplyr verbs** — filter/mutate/arrange/summarise and pipe semantics.
  - Real-world: Monthly KPI reports audited by non-programmers reading code.
- **5. tidyr reshaping** — pivot_longer/wider and making tidy data boundaries explicit.
  - Real-world: Chart-ready data from messy wide hospital exports.
- **6. ggplot2 grammar of graphics** — Layers, scales, facets and publication themes.
  - Real-world: Journal-ready figures reproducible from script in one command.
- **7. Strings and regex (stringr)** — Safe captures, factor levels and locale-aware sorting
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — R Practice

### Q39. You're using R Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** R Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Redux Practice

### Q40. What is Redux Practice, and when do you reach for it?

**Answer:** Redux Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'Redux Practice' → Indexed from its source repo
## Code — Redux Practice

### Q41. Write and explain code demonstrating Redux Practice. What does it output and why?

**Answer:** Redux Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# Redux Practice — essential notes

Repo topic: `Redux_Practice` · 16 lessons · full lessons live in that repo.

## Topics
- **1. Redux mental model** — Single store, actions, reducers and unidirectional data flow.
  - Real-world: Predictable cart state shared by header, page and drawer.
- **2. Actions and action creators** — Typed action shapes and serialisable payloads only.
  - Real-world: Analytics middleware seeing every meaningful user intent.
- **3. Reducers and immutable updates** — Immer co-location, draft mutations and structural sharing.
  - Real-world: Todo/order lists updated without accidental mutation bugs.
- **4. combineReducers and slice design** — Feature slices with clear ownership and selectors.
  - Real-world: Auth, cart and notifications evolving in separate teams.
- **5. Redux Toolkit (RTK) essentials** — configureStore, createSlice and RTK Query rationale.
  - Real-world: Boilerplate-light stores that still enforce serialisability.
- **6. Selectors and memoisation** — reselect-style derived data and avoiding render storms.
  - Real-world: Filtered product lists recomputed only when inputs change.
- **7. Middleware and thunk patterns** — Async thunks vs liste
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Redux Practice

### Q42. You're using Redux Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Redux Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — ROS 2 Practice

### Q43. What is ROS 2 Practice, and when do you reach for it?

**Answer:** ROS 2 Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'ROS 2 Practice' → Indexed from its source repo
## Code — ROS 2 Practice

### Q44. Write and explain code demonstrating ROS 2 Practice. What does it output and why?

**Answer:** ROS 2 Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# ROS 2 Practice — essential notes

Repo topic: `Ros__` · 18 lessons · full lessons live in that repo.

## Topics
- **1. ROS 2 mental model: nodes, topics, services** — DDS pub/sub decoupling sensors from consumers.
  - Real-world: A robot whose camera node swaps without touching planning code.
- **2. Workspaces, colcon and package layout** — ament_cmake/ament_python builds and overlay sourcing.
  - Real-world: Team repos where every PC builds identically.
- **3. Topics and message types** — Publish/subscribe QoS, custom messages and bandwidth budgets.
  - Real-world: Lidar streams throttled so the planner never starves.
- **4. Services and actions** — Request/response vs long-running goals with feedback/cancel.
  - Real-world: Arm motions reporting progress and cancellable mid-move.
- **5. TF2 transforms** — Frame trees, timestamps and extrapolation pitfalls.
  - Real-world: Sensor fusion where a stale transform silently corrupts maps.
- **6. Launch files and parameters** — Composable launches, YAML params and namespacing.
  - Real-world: One launch file bringing up sim or real hardware identically.
- **7. rqt and debugging tools** — Graph introspection, topic echo/hz and bag insp
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — ROS 2 Practice

### Q45. You're using ROS 2 Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** ROS 2 Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Scala Practice

### Q46. What is Scala Practice, and when do you reach for it?

**Answer:** Scala Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'Scala Practice' → Indexed from its source repo
## Code — Scala Practice

### Q47. Write and explain code demonstrating Scala Practice. What does it output and why?

**Answer:** Scala Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# Scala Practice — essential notes

Repo topic: `Scala` · 16 lessons · full lessons live in that repo.

## Topics
- **1. Scala 3 setup: sbt/mill, dotty** — Build tooling, -Werror discipline and REPL-driven exploration.
  - Real-world: Teams standardised on one reproducible build.
- **2. Values, types and inference** — val-first immutability and type inference boundaries.
  - Real-world: Codebases where mutation is the explicit exception.
- **3. Case classes, enums and pattern matching** — Algebraic modelling and exhaustive matches with the compiler's help.
  - Real-world: Domain states that cannot be constructed invalidly.
- **4. Collections and for-comprehensions** — Immutable collections, views and comprehension desugaring.
  - Real-world: ETL transforms readable as pipelines with error handling.
- **5. Functions, higher-order functions and closures** — First-class functions and currying trade-offs in Scala 3.
  - Real-world: Combinators building DSLs for configuration.
- **6. Traits, mixing and the cake pattern** — Stackable traits, self-types and DI without frameworks.
  - Real-world: Pluggable behaviours composed per deployment.
- **7. Generics, variance and bounds** — Covaria
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.
## Scenario — Scala Practice

### Q48. You're using Scala Practice in a real system and it misbehaves under load/edge cases. What breaks first and how do you fix it?

**Answer:** Scala Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge cases — empty/degenerate input, boundary values, shared-state mutation — (3) add a guard plus a regression test. Real-world anchor: Indexed from its source repo.
**Revision tip:** Answer pattern: reproduce → isolate → guard → test. Say it out loud.
## Concept — Streamlit Practice

### Q49. What is Streamlit Practice, and when do you reach for it?

**Answer:** Streamlit Practice In practice: Indexed from its source repo.
**Revision tip:** One-line hook: 'Streamlit Practice' → Indexed from its source repo
## Code — Streamlit Practice

### Q50. Write and explain code demonstrating Streamlit Practice. What does it output and why?

**Answer:** Streamlit Practice Run the lesson code, predict the output first, then verify — that prediction habit is what interviewers probe.
```markdown
# Streamlit Practice — essential notes

Repo topic: `Streamlit` · 15 lessons · full lessons live in that repo.

## Topics
- **1. Streamlit execution model** — Apps rerun top-to-bottom on every interaction; caching is explicit.
  - Real-world: Dashboards that feel instant because expensive work is cached.
- **2. Widgets and inputs** — Sliders/selectboxes/text inputs bound to state, and their rerun costs.
  - Real-world: Analytics tools non-programmers can drive safely.
- **3. st.cache_data / st.cache_resource** — Memoising dataframes vs singletons (models, connections).
  - Real-world: A model loaded once per session, not per click.
- **4. Layout: columns, tabs, sidebar, containers** — Composing readable pages without HTML soup.
  - Real-world: Report pages stakeholders actually read.
- **5. Charts: native, Plotly, Altair, PyDeck** — Choosing chart libs and their serialisation costs.
  - Real-world: Map dashboards over delivery data (see practice/plot.py).
- **6. Session state patterns** — Initialising, guarding and namespacing session_state keys.
  - Real-world: Multi-step forms that survive reruns without losing input.
- **7. Forms and batching interactions** — st.form batching so
```
**Revision tip:** Revise by typing this from memory, then diff against the lesson.

## Rapid-fire revision table (last-day drill)
| # | Topic | 10-second answer hook |
|---|---|---|
| 1 | Concept — Assembly Language Practice | Assembly Language Practice In practice: Indexed from its source repo. |
| 2 | Code — Assembly Language Practice | Assembly Language Practice Run the lesson code, predict the output first, then verify — that prediction habit  |
| 3 | Scenario — Assembly Language Practice | Assembly Language Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check th |
| 4 | Concept — Big Data Frameworks Practice | Big Data Frameworks Practice In practice: Indexed from its source repo. |
| 5 | Code — Big Data Frameworks Practice | Big Data Frameworks Practice Run the lesson code, predict the output first, then verify — that prediction habi |
| 6 | Scenario — Big Data Frameworks Practice | Big Data Frameworks Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check  |
| 7 | Concept — C Practice | C Practice In practice: Indexed from its source repo. |
| 8 | Code — C Practice | C Practice Run the lesson code, predict the output first, then verify — that prediction habit is what intervie |
| 9 | Scenario — C Practice | C Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge c |
| 10 | Concept — Docker Practice | Docker Practice In practice: Indexed from its source repo. |
| 11 | Code — Docker Practice | Docker Practice Run the lesson code, predict the output first, then verify — that prediction habit is what int |
| 12 | Scenario — Docker Practice | Docker Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic e |
| 13 | Concept — Framer Motion Practice | Framer Motion Practice In practice: Indexed from its source repo. |
| 14 | Code — Framer Motion Practice | Framer Motion Practice Run the lesson code, predict the output first, then verify — that prediction habit is w |
| 15 | Scenario — Framer Motion Practice | Framer Motion Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the cl |
| 16 | Concept — Go System Design Practice | Go System Design Practice In practice: Indexed from its source repo. |
| 17 | Code — Go System Design Practice | Go System Design Practice Run the lesson code, predict the output first, then verify — that prediction habit i |
| 18 | Scenario — Go System Design Practice | Go System Design Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the |
| 19 | Concept — Java DSA Practice | Java DSA Practice In practice: Indexed from its source repo. |
| 20 | Code — Java DSA Practice | Java DSA Practice Run the lesson code, predict the output first, then verify — that prediction habit is what i |
| 21 | Scenario — Java DSA Practice | Java DSA Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic |
| 22 | Concept — Julia Practice | Julia Practice In practice: Indexed from its source repo. |
| 23 | Code — Julia Practice | Julia Practice Run the lesson code, predict the output first, then verify — that prediction habit is what inte |
| 24 | Scenario — Julia Practice | Julia Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic ed |
| 25 | Concept — Kotlin Practice | Kotlin Practice In practice: Indexed from its source repo. |
| 26 | Code — Kotlin Practice | Kotlin Practice Run the lesson code, predict the output first, then verify — that prediction habit is what int |
| 27 | Scenario — Kotlin Practice | Kotlin Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic e |
| 28 | Concept — Kubernetes Practice | Kubernetes Practice In practice: Indexed from its source repo. |
| 29 | Code — Kubernetes Practice | Kubernetes Practice Run the lesson code, predict the output first, then verify — that prediction habit is what |
| 30 | Scenario — Kubernetes Practice | Kubernetes Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the class |
| 31 | Concept — LLM From Scratch | LLM From Scratch In practice: Indexed from its source repo. |
| 32 | Code — LLM From Scratch | LLM From Scratch Run the lesson code, predict the output first, then verify — that prediction habit is what in |
| 33 | Scenario — LLM From Scratch | LLM From Scratch Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic  |
| 34 | Concept — PySide6 GUI Practice | PySide6 GUI Practice In practice: Indexed from its source repo. |
| 35 | Code — PySide6 GUI Practice | PySide6 GUI Practice Run the lesson code, predict the output first, then verify — that prediction habit is wha |
| 36 | Scenario — PySide6 GUI Practice | PySide6 GUI Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the clas |
| 37 | Concept — R Practice | R Practice In practice: Indexed from its source repo. |
| 38 | Code — R Practice | R Practice Run the lesson code, predict the output first, then verify — that prediction habit is what intervie |
| 39 | Scenario — R Practice | R Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic edge c |
| 40 | Concept — Redux Practice | Redux Practice In practice: Indexed from its source repo. |
| 41 | Code — Redux Practice | Redux Practice Run the lesson code, predict the output first, then verify — that prediction habit is what inte |
| 42 | Scenario — Redux Practice | Redux Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic ed |
| 43 | Concept — ROS 2 Practice | ROS 2 Practice In practice: Indexed from its source repo. |
| 44 | Code — ROS 2 Practice | ROS 2 Practice Run the lesson code, predict the output first, then verify — that prediction habit is what inte |
| 45 | Scenario — ROS 2 Practice | ROS 2 Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic ed |
| 46 | Concept — Scala Practice | Scala Practice In practice: Indexed from its source repo. |
| 47 | Code — Scala Practice | Scala Practice Run the lesson code, predict the output first, then verify — that prediction habit is what inte |
| 48 | Scenario — Scala Practice | Scala Practice Diagnose in this order: (1) reproduce with the smallest failing input, (2) check the classic ed |
| 49 | Concept — Streamlit Practice | Streamlit Practice In practice: Indexed from its source repo. |
| 50 | Code — Streamlit Practice | Streamlit Practice Run the lesson code, predict the output first, then verify — that prediction habit is what  |

## Common mistakes interviewers probe for
| Mistake | Why it hurts | Do instead |
|---|---|---|
| Skipping edge cases (empty/boundary inputs) | First test an interviewer adds | Test empty, single, duplicate, boundary cases first |
| Mutating shared input silently | Corrupts caller's data; hidden-test killer | Return new results; document mutation if it is the contract |
| Naming tools without an example | Sounds memorised, not practised | One concrete real-world example per concept (in §6 of each lesson) |
| No complexity/reliability sense | Senior roles ask 'what happens at 10× load?' | State cost, failure mode, and the guard/test for each |
| Not verifying by running/testing | 'Works on paper' fails live coding | Run it, add a test, show the output |

## 7-day revision plan
| Day | Do | Done when |
|---|---|---|
| 1 | Q1–15 aloud, mark misses | You can explain each missed one in 30s |
| 2 | Q16–30 (type every code answer) | Code compiles/runs from memory |
| 3 | Q31–50 (scenario order: reproduce→isolate→guard→test) | Each scenario answered in that order |
| 4 | Re-do all marked misses only | Miss list shrinks by half |
| 5 | Rapid-fire table, timed (10s per row) | No row stalls you |
| 6 | Teach-back: record yourself answering 10 random Qs | No filler, concrete examples |
| 7 | Light pass over rapid-fire + mistakes table | Confident, rested, early night |
