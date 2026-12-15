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
- **7. Namespaces, quotas and RBAC** — Least-privilege service accounts and resource quotas.
  - Real-world: One compromised pod cannot touch another team's workloads.
- **8. StatefulSets and persistent volumes** — Stable identity, PVCs, storage classes and snapshots.
  - Real-world: Databases with ordered, durable identity per replica.
- **9. Helm charts** — Values, templating pitfalls and chart versioning.
  - Real-world: Reusable app packages versioned like software.
- **10. kustomize overlays** — Base + environment patches without copy-paste manifests.
  - Real-world: Dev/stage/prod differing by auditable overlays.
- **11. Scheduling: requests, limits, affinities** — CPU/memory requests, priority classes and node affinity.
  - Real-world: Pods landing where capacity actually exists.
- **12. Autoscaling: HPA/VPA survey** — Metric-driven replicas and stability windows.
  - Real-world: Traffic spikes absorbed without manual scaling pages.
- **13. Observability: logs, metrics, events** — kubectl explain/events, node conditions and kube-state-metrics.
  - Real-world: 'Why is my pod pending?' answered from events alone.
- **14. Troubleshooting playbook** — describe/logs/exec/top and common failure signatures.
  - Real-world: On-call runbooks that cut MTTR from hours to minutes.
- **15. Local clusters: kind/minikube** — Ephemeral clusters for CI and dev parity.
  - Real-world: Manifests tested in CI against a real apiserver.
- **16. Security hardening (PSS, NetworkPolicies)** — Pod Security Standards, default-deny policies and image scanning.
  - Real-world: Blast-radius limits a security review can sign.
- **17. GitOps survey (Argo CD/Flux)** — Reconciled GitOps loops, drift detection and sync waves.
  - Real-world: Production state provable from Git history alone.
- **18. Capstone: deploy a 2-tier app to kind** — Deployment + Service + Ingress + ConfigMap with probes and rollback demo.
  - Real-world: A complete, documented k8s release cycle.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
