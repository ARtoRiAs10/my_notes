# Git & GitHub Mastery — essential notes

Repo topic: `github` · 18 lessons · full lessons live in that repo.

## Topics
- **1. Git fundamentals: objects, refs, index** — Blobs/trees/commits, HEAD, and what git actually stores.
  - Real-world: Explaining any repo state from first principles in an incident.
- **2. Working tree, staging, commits** — add/commit/amend discipline and atomic changesets.
  - Real-world: Reviews that read as stories, bisections that land on one commit.
- **3. Branching and merging strategies** — Merge vs rebase vs squash and when each protects history.
  - Real-world: Trunk-based teams shipping daily with reviewable history.
- **4. Remotes, fetch/pull/push and upstream** — Tracking branches, force-with-lease and protected branches.
  - Real-world: Never losing work to a careless force-push.
- **5. History rewriting safely** — Interactive rebase, fixup commits and reflog recovery.
  - Real-world: Cleaning a feature branch before review without losing work.
- **6. Pull requests and code review** — Small PRs, reviewer checklists and CODEOWNERS.
  - Real-world: Reviews that catch bugs, not formatting nits.
- **7. Issues, projects and templates** — Issue templates, labels, milestones and project boards.
  - Real-world: Bug reports with repro steps instead of 'it broke'.
- **8. GitHub Actions fundamentals** — Jobs/steps/runners, caching and workflow triggers.
  - Real-world: CI running on every PR with identical results.
- **9. Actions hardening** — Pinning actions by SHA, least-privilege permissions and secret scoping.
  - Real-world: Supply-chain attacks blocked by pinning + permissions.
- **10. Dependabot and dependency hygiene** — Automated update PRs, grouping and security alerts.
  - Real-world: CVE patches landing within days, not audit cycles.
- **11. Releases, tags and changelogs** — Semver tags, generated notes and provenance attestations.
  - Real-world: Users upgrading with confidence from release notes.
- **12. Branch protection and rulesets** — Required checks, reviews and admin bypass policies.
  - Real-world: Main always green — enforced by the platform, not hope.
- **13. Secrets, environments and OIDC deploys** — Environment secrets, OIDC to cloud providers, no long-lived keys.
  - Real-world: Deployments with short-lived credentials auditors love.
- **14. GitHub CLI (gh) workflows** — gh pr/issue/run commands and scripted triage.
  - Real-world: Bulk operations across 50 repos from one terminal.
- **15. Signed commits and verification** — GPG/SSH signing and verified-commit badges.
  - Real-world: Proof authorship in regulated environments.
- **16. Submodules, LFS and large files** — When submodules help/hurt and LFS for binaries/models.
  - Real-world: Repos staying cloneable in seconds, not gigabytes.
- **17. Forks and contributing upstream** — Fork remotes, upstream sync and PR etiquette.
  - Real-world: Contributing fixes to projects you do not own.
- **18. README and repo presentation** — Badges, quick-starts and docs that survive audits.
  - Real-world: First impressions that convert visitors into users.

## How to learn this repo
Work lessons in order, do each practice assignment, finish with the capstone. See that repo's README progress tracker.
