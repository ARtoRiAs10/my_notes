# Jenkins Practice — essential notes

Repo topic: `jenkins` · 15 lessons · full lessons live in that repo.

## Topics
- **1. Jenkins architecture and controllers/agents** — Controller vs agents, executors and label-based scheduling.
  - Real-world: Builds running on agents that match production toolchains.
- **2. Declarative vs scripted pipelines** — Jenkinsfile stages, parallel blocks and post conditions.
  - Real-world: Pipelines readable by the whole team in code review.
- **3. Pipeline-as-code hygiene** — Linting Jenkinsfiles, shared libraries and versioned config.
  - Real-world: A pipeline bug fixed by a normal PR, tested on a branch.
- **4. Credentials and secrets handling** — Credentials store, masking and least-privilege scopes.
  - Real-world: No secrets echoed into build logs, ever.
- **5. Build triggers and webhooks** — Push SCM, polling trade-offs and branch indexing.
  - Real-world: Merges building automatically within seconds.
- **6. Maven/Gradle/Node/Python builds in Jenkins** — Tool installers, caching and workspace cleanup.
  - Real-world: Polygot repos building identically on every agent.
- **7. Testing stages and test reports** — JUnit reporting, flaky-test quarantine patterns.
  - Real-world: Red builds developers trust, with history.
- **8. Docker builds and publishing from Jenkins** — Buildx in pipelines, registry login hygiene and image scanning.
  - Real-world: Tagged images pushed only on green main builds.
- **9. Deployments and approvals** — Manual gates (input), environments and rollback stages.
  - Real-world: Production deploys with named human approval.
- **10. Matrix builds and parallelisation** — Axes, fail-fast settings and executor economics.
  - Real-world: A 40-minute suite finishing in 9 with parallelism.
- **11. Notifications and failure triage** — Slack/email on failure vs noise budgets, culprit identification.
  - Real-world: Broken builds fixed by owners within the hour.
- **12. Security hardening Jenkins** — Signup lockdown, CSRF crumbs, agent trust boundaries.
  - Real-world: A controller that is not a universal root shell.
- **13. Backups, JCasC and config as code** — Configuration-as-Code YAML and controller backups.
  - Real-world: Controller rebuilds from Git after corruption.
- **14. Shared libraries** — vars/ steps and library versioning/testing.
  - Real-world: One hardened pipeline reused by 30 repos.
- **15. Capstone: full CI/CD Jenkinsfile for a Python service** — Checkout→test→scan→docker→(manual) deploy with reports.
  - Real-world: A production-shaped Jenkins project with docs.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
