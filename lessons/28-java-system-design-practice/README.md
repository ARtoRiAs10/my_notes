# Notes — Java System Design Practice

## Subtopics
- Clarifying requirements and estimation
- API and data model design
- Scaling reads: caching layers
- Scaling writes: sharding and partitioning
- Load balancing and stateless tiers
- Databases: SQL vs NoSQL selection
- Replication and failover
- Consistency models and CAP trade-offs
- Queues, streams and async processing
- Search and secondary indexes
- Rate limiting and abuse protection
- Observability: logs, metrics, traces
- Security in system design
- Cost engineering
- Case study: URL shortener at scale
- Case study: news feed / timeline
- Case study: chat system
- Case study: payment ledger
- Failure drills and chaos thinking
- Design doc craft

## Code example
See the `java_system_design_practice` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- Clarifying requirements and estimation: Interview and design-doc sessions scoped before any box is drawn.
- API and data model design: APIs versioned for years without breaking mobile clients.
- Scaling reads: caching layers: Product pages served in 40ms from edge cache during a sale.
- Scaling writes: sharding and partitioning: A chat service writing 1M msg/min across shards evenly.
- Load balancing and stateless tiers: Deployments with zero dropped connections.

## 9. Hints & solutions (progressive — peek only when stuck)

<details><summary>💡 Hint 1 — the concept</summary>

Java System Design Practice
</details>

<details><summary>💡 Hint 2 — approach</summary>

1) Restate the task in one sentence. 2) Handle empty/boundary inputs first. 3) Write the smallest version using Java System Design Practice. 4) Run it, compare with the expected output in §4, then extend.
</details>

<details><summary>✅ Full solution</summary>

The complete worked solution is the lesson code file (`notes.md`) — run it and adapt it to your assignment variant. Real-world check: Indexed from its source repo.
</details>

