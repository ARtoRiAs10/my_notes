# Erlang Practice — essential notes

Repo topic: `erlang_` · 21 lessons · full lessons live in that repo.

## Topics
- **1. Erlang shell, atoms, numbers and strings** — Immutable literals, atoms as labels, and evaluating expressions in the REPL/observer.
  - Real-world: Debugging a telecom switch node live without restarting it.
- **2. Variables, tuples and lists** — Single-assignment pattern matching, tuples for fixed records, lists for sequences.
  - Real-world: Parsing protocol frames where shape-validated tuples reject corrupt packets.
- **3. Pattern matching and case/if** — Matching as assertion + branching; guards restrict matches safely.
  - Real-world: Routing chat messages by type without nested if-chains.
- **4. Functions, funs and scopes** — Named functions per module, anonymous funs, recursion as the loop construct.
  - Real-world: Message handlers in gen_server actors across a chat backend.
- **5. Lists and higher-order functions** — lists:map/filter/foldl, comprehensions and tail recursion for large lists.
  - Real-world: Streaming call-detail records through billing transforms.
- **6. Maps and records** — Maps for dynamic keys, records for compile-time field names.
  - Real-world: JSON-like event payloads in telemetry pipelines.
- **7. Modules, export lists and compile** — Export discipline, -module/-export, dialyzer-friendly specs.
  - Real-world: Libraries published to hex.pm used by many BEAM services.
- **8. Processes and message passing** — Spawned processes, mailboxes, selective receive and isolation.
  - Real-world: One process per websocket connection in a chat server.
- **9. Links, monitors and supervision basics** — Exit signals, links vs monitors, and letting supervisors restart crashed workers.
  - Real-world: A banking node that restarts a dead session process in milliseconds.
- **10. OTP behaviours: gen_server** — The gen_server callback loop for stateful servers with call/cast discipline.
  - Real-world: Rate limiters and presence servers holding hot state.
- **11. OTP: gen_statem and events** — Explicit state machines for protocol states (connecting, auth, streaming).
  - Real-world: SIP/WebRTC signalling state machines in telecom/media.
- **12. Supervision trees and applications** — Restart strategies (one_for_one/all_for_one) and application resource files.
  - Real-world: Self-healing clusters where a crashed cache worker restarts alone.
- **13. ETS and DETS tables** — In-memory ETS tables shared across processes, heir and ownership rules.
  - Real-world: Session stores and lookup caches read by thousands of processes.
- **14. Concurrency patterns and patterns in ETS** — Actor model, pipeline/filter stages and back-pressure via mailbox discipline.
  - Real-world: Log ingestion pipelines where a slow stage must not OOM the node.
- **15. Error handling: try/catch and exits** — try...of...catch semantics and never swallowing errors silently.
  - Real-world: Payment workers quarantining poison messages instead of crash-looping.
- **16. Distributed Erlang: nodes and clusters** — Node names, ping, global registration and split-brain awareness.
  - Real-world: Multi data-centre chat clusters with presence routing.
- **17. Mnesia: distributed database** — Schema, dirty vs transactional access, replication trade-offs.
  - Real-world: Subscriber directories replicated across telecom nodes.
- **18. Binary syntax and protocols** — Bitstring matching for wire protocols (<<A:8, B/binary>>).
  - Real-world: Parsing RTP/AMQP/Modbus frames byte-exactly.
- **19. EUnit and Common Test** — Unit tests colocated in modules and system tests over real nodes.
  - Real-world: CI gates for telecom-grade code with 99.999% uptime targets.
- **20. Release handling and upgrades** — Relup/hot code loading, versioned releases and rollback.
  - Real-world: Upgrading a live switch without dropping calls.
- **21. Performance profiling and tuning** — Profiling with fprof/eprof, message-copy reduction and binary-size discipline.
  - Real-world: Tuning a message relay from 50k to 200k msg/s per node.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
