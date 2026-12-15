# Notes — Kubernetes Practice

## Subtopics
- Kubernetes objects and declarative model
- Pods, containers and probes
- Deployments, ReplicaSets, rollouts
- Services and discovery
- Ingress and gateways
- ConfigMaps, Secrets, env injection
- Namespaces, quotas and RBAC
- StatefulSets and persistent volumes
- Helm charts
- kustomize overlays
- Scheduling: requests, limits, affinities
- Autoscaling: HPA/VPA survey
- Observability: logs, metrics, events
- Troubleshooting playbook
- Local clusters: kind/minikube
- Security hardening (PSS, NetworkPolicies)
- GitOps survey (Argo CD/Flux)
- Capstone: deploy a 2-tier app to kind

## Code example
See the `Kubernetes-Practice` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- Kubernetes objects and declarative model: Clusters reconciled to desired state, not hand-tweaked snowflakes.
- Pods, containers and probes: Bad deploys detected and rolled back automatically.
- Deployments, ReplicaSets, rollouts: Zero-downtime releases at 3pm on a Tuesday.
- Services and discovery: Services reached by stable DNS names across pod churn.
- Ingress and gateways: One public entrypoint with per-app TLS and rate limits.

## 9. Hints & solutions (progressive — peek only when stuck)

<details><summary>💡 Hint 1 — the concept</summary>

Kubernetes Practice
</details>

<details><summary>💡 Hint 2 — approach</summary>

1) Restate the task in one sentence. 2) Handle empty/boundary inputs first. 3) Write the smallest version using Kubernetes Practice. 4) Run it, compare with the expected output in §4, then extend.
</details>

<details><summary>✅ Full solution</summary>

The complete worked solution is the lesson code file (`notes.md`) — run it and adapt it to your assignment variant. Real-world check: Indexed from its source repo.
</details>

