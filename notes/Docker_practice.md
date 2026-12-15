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
  - Real-world: Microservices that find each other by name, not IPs.
- **8. Docker Compose for local stacks** — Services, healthchecks, profiles and env files.
  - Real-world: One-command dev environments matching production topology.
- **9. Environment and secrets handling** — Build args vs runtime env, secrets mounts and never bake keys.
  - Real-world: Images safe to publish to a public registry.
- **10. Users, capabilities and rootless** — Non-root USER, dropped caps and read-only filesystems.
  - Real-world: Containers that cannot trivially escalate if compromised.
- **11. Healthchecks and graceful shutdown** — HEALTHCHECK, PID 1 signal handling and stop signals.
  - Real-world: Zero-downtime deploys without dropped requests.
- **12. Image registries and tagging** — GHCR/ECR, semver tags and immutable digests.
  - Real-world: Rollbacks by digest when a tag was overwritten.
- **13. Scanning and SBOM (Trivy/Syft)** — Vulnerability gates in CI and licence inventories.
  - Real-world: Ship/no-ship decisions based on evidence, not hope.
- **14. Resource limits and observability** — CPU/mem flags, stats and log drivers.
  - Real-world: Noisy-neighbour containers throttled before they starve neighbours.
- **15. Compose for production-shaped staging** — Restart policies, log rotation and backup volumes.
  - Real-world: Staging that catches production failure modes early.
- **16. Debugging build failures** — Buildx history, layer inspection and common cache traps.
  - Real-world: 'Works on my machine' images reproduced in CI.
- **17. Capstone: containerise a Python API + DB** — Multi-stage image, compose stack, healthchecks and scan-clean gates.
  - Real-world: A deployable service with a runbook.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
