# Notes — Erlang Practice

## Subtopics
- Erlang shell, atoms, numbers and strings
- Variables, tuples and lists
- Pattern matching and case/if
- Functions, funs and scopes
- Lists and higher-order functions
- Maps and records
- Modules, export lists and compile
- Processes and message passing
- Links, monitors and supervision basics
- OTP behaviours: gen_server
- OTP: gen_statem and events
- Supervision trees and applications
- ETS and DETS tables
- Concurrency patterns and patterns in ETS
- Error handling: try/catch and exits
- Distributed Erlang: nodes and clusters
- Mnesia: distributed database
- Binary syntax and protocols
- EUnit and Common Test
- Release handling and upgrades
- Performance profiling and tuning

## Code example
See the `erlang_` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- Erlang shell, atoms, numbers and strings: Debugging a telecom switch node live without restarting it.
- Variables, tuples and lists: Parsing protocol frames where shape-validated tuples reject corrupt packets.
- Pattern matching and case/if: Routing chat messages by type without nested if-chains.
- Functions, funs and scopes: Message handlers in gen_server actors across a chat backend.
- Lists and higher-order functions: Streaming call-detail records through billing transforms.
