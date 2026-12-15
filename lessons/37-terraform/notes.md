# Terraform Practice — essential notes

Repo topic: `terraform` · 17 lessons · full lessons live in that repo.

## Topics
- **1. IaC mental model and workflow** — plan/apply/destroy, state files and drift concepts.
  - Real-world: Infrastructure reviewed like code before it touches cloud accounts.
- **2. HCL syntax essentials** — Blocks, references, expressions and dynamic blocks.
  - Real-world: Readable modules a reviewer can audit line by line.
- **3. Providers and version pinning** — required_providers, lock files and provider upgrades.
  - Real-world: Plans that stay identical until an upgrade is deliberate.
- **4. State management and backends** — Remote state, locking, state surgery risks and imports.
  - Real-world: Teams applying safely without state corruption races.
- **5. Variables, locals, outputs and data sources** — Typed variables with validation and data-source lookups.
  - Real-world: Environments parameterised without hard-coded IDs.
- **6. Modules: structure and composition** — Reusable modules, versioning and composition patterns.
  - Real-world: A VPC module reused by 12 services consistently.
- **7. Resources lifecycle: create/update/replace** — -target dangers, replace triggers and taint concepts.
  - Real-world: Zero-downtime replacements planned, not stumbled into.
- **8. Workspaces vs per-env directories** — Trade-offs and the per-env-directory recommendation.
  - Real-world: Promotion dev→prod through the same reviewed code.
- **9. Looping: count vs for_each** — Stable addressing and moved blocks for refactors.
  - Real-world: Renames that do not destroy and recreate production resources.
- **10. Functions and expressions deep dive** — for expressions, conditionals and error handling in HCL.
  - Real-world: Generated rulesets for firewalls and IAM policies.
- **11. Testing terraform (native tests + terratest survey)** — terraform test with mocked providers in CI.
  - Real-world: Plans proven before apply, in pull requests.
- **12. Policy checks: checkov/tfsec/OPA** — Guardrails failing insecure plans in CI.
  - Real-world: Public buckets and open SGs blocked pre-merge.
- **13. Secrets handling** — Never in state plaintext care, external secret stores, rotation.
  - Real-world: No credentials in Git history, ever.
- **14. Drift detection and reconciliation** — Scheduled plan -detailed-exitcode and auto-issues.
  - Real-world: Silent console edits surfaced within a day.
- **15. Importing existing infrastructure** — import blocks and config generation workflow.
  - Real-world: Adopting hand-built stacks into IaC safely.
- **16. Cost and tagging discipline** — Tagging providers, cost estimation in CI.
  - Real-world: Finance can attribute every resource to an owner.
- **17. Capstone: VPC + app module, two environments** — Network, compute, outputs and CI plan checks for dev/prod.
  - Real-world: A reviewable, multi-environment Terraform project.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
