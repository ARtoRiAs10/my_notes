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
  - Real-world: Analysts querying raw event tables in SQL without writing Spark code.
- **7. Apache Hudi** — Upsert/delete-optimised table format for streaming ingestion into lakes.
  - Real-world: CDC streams landing as queryable tables with record-level deletes.
- **8. Apache Iceberg** — Open table format with hidden partitioning and schema evolution.
  - Real-world: Partition pruning over years of partitioned history without table rewrites.
- **9. Apache Kafka** — Durable log-based streaming: topics, partitions, consumer groups, exactly-once-effects via idempotency.
  - Real-world: Order events fanning out to billing, search and analytics consumers independently.
- **10. Apache Spark** — Distributed batch/stream compute over Resilient Distributed Datasets and DataFrames with Catalyst optimiser.
  - Real-world: Reprocessing a day of clickstream into hourly aggregates with joins across 2TB.
- **11. Apache Trino/Presto** — Federated SQL across lakes, warehouses and streams in one query.
  - Real-world: One SQL question spanning S3 tables and a legacy warehouse.
- **12. Dagster** — Asset-oriented orchestration with software-defined assets and freshness checks.
  - Real-world: Data platform teams declaring assets with lineage built in.
- **13. Delta Lake** — ACID table format on object storage with time travel and schema enforcement.
  - Real-world: Merging streaming upserts into a lake table without duplicates.
- **14. Google BigQuery** — Serverless warehouse with columnar storage and ML built in.
  - Real-world: Ad-hoc petabyte scans analysed in seconds by marketing data teams.
- **15. Snowflake** — Cloud data warehouse: separation of storage/compute, zero-copy clones.
  - Real-world: Finance month-end queries bursting compute without tuning clusters.
- **16. dbt** — SQL transformations with versioned models, tests and docs built into the repo.
  - Real-world: Analytics engineers shipping tested models instead of unreviewed SQL scripts.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
