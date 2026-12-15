# Notes — Advanced Erlang Practice

## Subtopics
- Advanced OTP patterns
- Mnesia deep issues and alternatives
- Cluster membership and split-brain
- Large-scale concurrency tuning
- NIFs and ports
- Dialyzer and typespecs
- Observer, tracing and live debugging
- Release engineering

## Code example
See the `more_practice_in_erlang` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- Advanced OTP patterns: Shard routing for game servers behind one logical service.
- Mnesia deep issues and alternatives: Replacing a thrashing Mnesia table with segmented ETS shards.
- Cluster membership and split-brain: Multi-region presence that survives a partition without data loss.
- Large-scale concurrency tuning: Fixing a node where one mailbox grew to 10M messages.
- NIFs and ports: Compression/encryption offload without risking node crashes.
