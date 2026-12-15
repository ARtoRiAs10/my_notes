# Advanced Erlang Practice — essential notes

Repo topic: `more_practice_in_erlang` · 8 lessons · full lessons live in that repo.

## Topics
- **1. Advanced OTP patterns** — gen_event, pools (worker supervision), and registration naming strategies.
  - Real-world: Shard routing for game servers behind one logical service.
- **2. Mnesia deep issues and alternatives** — Fragmentation, transactions vs dirty reads, and when to pick ETS/Redis instead.
  - Real-world: Replacing a thrashing Mnesia table with segmented ETS shards.
- **3. Cluster membership and split-brain** — Net splits, quorum decisions and conflict resolution strategies.
  - Real-world: Multi-region presence that survives a partition without data loss.
- **4. Large-scale concurrency tuning** — Scheduler utilisation, dirty schedulers for NIFs, and mailbox monitoring.
  - Real-world: Fixing a node where one mailbox grew to 10M messages.
- **5. NIFs and ports** — Calling C safely (or avoiding it) and when ports beat NIFs for isolation.
  - Real-world: Compression/encryption offload without risking node crashes.
- **6. Dialyzer and typespecs** — Specs that catch bugs at compile time across large codebases.
  - Real-world: Catching wrong-shape tuples before a production release train.
- **7. Observer, tracing and live debugging** — Observer GUI, dbg tracing and remote shell on production nodes.
  - Real-world: Diagnosing a latency spike on a live banking node.
- **8. Release engineering** — Rebar3 releases, boot scripts and zero-downtime upgrades.
  - Real-world: Weekly hot upgrades to a telephony platform with no dropped calls.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
