# Notes — Terraform Practice

## Subtopics
- IaC mental model and workflow
- HCL syntax essentials
- Providers and version pinning
- State management and backends
- Variables, locals, outputs and data sources
- Modules: structure and composition
- Resources lifecycle: create/update/replace
- Workspaces vs per-env directories
- Looping: count vs for_each
- Functions and expressions deep dive
- Testing terraform (native tests + terratest survey)
- Policy checks: checkov/tfsec/OPA
- Secrets handling
- Drift detection and reconciliation
- Importing existing infrastructure
- Cost and tagging discipline
- Capstone: VPC + app module, two environments

## Code example
See the `terraform` repo lessons.

## Practice assignment
Read the essential notes in `notes/`, then complete that repo's lesson assignments.

## Real-world
- IaC mental model and workflow: Infrastructure reviewed like code before it touches cloud accounts.
- HCL syntax essentials: Readable modules a reviewer can audit line by line.
- Providers and version pinning: Plans that stay identical until an upgrade is deliberate.
- State management and backends: Teams applying safely without state corruption races.
- Variables, locals, outputs and data sources: Environments parameterised without hard-coded IDs.
