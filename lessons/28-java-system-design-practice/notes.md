# Java System Design Practice — essential notes

Repo topic: `java_system_design_practice` · 20 lessons · full lessons live in that repo.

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
  - Real-world: Ledger (SQL) vs session store (Redis) vs feed (wide-column).
- **7. Replication and failover** — Async/sync replication, leader election and split-brain handling.
  - Real-world: Primary loss at 02:00 with reads continuing from replicas.
- **8. Consistency models and CAP trade-offs** — Strong vs eventual, read-your-writes and CRDT awareness.
  - Real-world: A cart that never loses items vs a presence map that tolerates staleness.
- **9. Queues, streams and async processing** — Kafka/SQS patterns, consumer groups and dead-letter queues.
  - Real-world: Orders processed exactly-once-effect via idempotent consumers.
- **10. Search and secondary indexes** — Inverted indexes, denormalisation and near-real-time sync.
  - Real-world: Product search staying fresh without hammering the primary DB.
- **11. Rate limiting and abuse protection** — Token buckets per user/IP, quotas and graceful degradation.
  - Real-world: Scrapers throttled while loyal users see no slowdown.
- **12. Observability: logs, metrics, traces** — Golden signals, SLOs, error budgets and alert design.
  - Real-world: Burn-rate alerts that page before users notice.
- **13. Security in system design** — AuthN/Z placement, secret handling, encryption in transit/at rest.
  - Real-world: Threat models drawn on the same diagram as the architecture.
- **14. Cost engineering** — Latency budgets per tier and cost per 1k requests.
  - Real-world: A design that meets SLO at 1/3 the naive cloud bill.
- **15. Case study: URL shortener at scale** — Redirect latency, ID generation, abuse and analytics pipelines.
  - Real-world: A tiny service designed for 10,000 redirect/s.
- **16. Case study: news feed / timeline** — Fan-out on write vs read, celebrity problem, decay ranking hooks.
  - Real-world: Feeds that stay fast when a celebrity posts.
- **17. Case study: chat system** — Presence, ordering, delivery guarantees and offline queues.
  - Real-world: WhatsApp-scale messaging essentials explained end to end.
- **18. Case study: payment ledger** — Double-entry invariants, idempotency and reconciliation jobs.
  - Real-world: A ledger auditors can re-derive from raw events.
- **19. Failure drills and chaos thinking** — Kill-the-mid-tier exercises, AZ evacuation game-days.
  - Real-world: Failures rehearsed before production rehearses them for you.
- **20. Design doc craft** — Context, options, decision, consequences — written for future readers.
  - Real-world: Design reviews where decisions survive staff turnover.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
