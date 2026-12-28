# Current OmAgents and Steward content refresh design

- **Date:** 2026-12-28
- **Status:** User requested implementation based on the current sibling repositories
- **Sources:** OmAgents `9d46cf4` (0.31.0 RC); Steward `771bf83` (implemented MVP plus image/chart/Compose delivery packaging)

## Intent

Replace stale version, maturity, capability, and quickstart content with claims grounded in the current product repositories. Do not turn Steward's implementation into an unsupported production-readiness claim.

## OmAgents

- Update every user-facing 0.30.0 marker to 0.31.0 and identify it as a release candidate, not a verified stable publication.
- Keep four hosts, 31 skills (16 OmAgents + 15 Superpowers), and the four exact install commands.
- Highlight the 0.31.0 Deep Research plan briefs/evidence helper and Pi live tool strip. Existing uncommitted website guide additions remain untouched.
- Replace blanket durable-jobs language with background jobs and host-specific persistence. Codex has no OmAgents Board, OpenCode/DSH Boards are process-local, and Pi persists per parent Session.
- Keep LSP and trusted-research claims host/OS gated.

## Steward

- Replace design-phase/runtime-not-implemented claims with **implemented MVP, unreleased source, pre-pilot / not production-cleared**. Package metadata is 0.1.0; no published release is claimed.
- Describe implemented CLI, provider adapters, SQLite/PostgreSQL storage, trusted Publisher, sandboxed Pi workers, dependency review, and maintenance workflows with their current limits.
- Replace the old approved-YAML hero terminal with real source-install and observe-only preflight commands. Require Python 3.12+, an observe-only configuration, and explicit environment secret references. Never show fabricated provider/daemon success.
- Link to the deployment runbook and retain design/plan/runbook links as useful documentation, not as the only existing artifacts.
- Update all five Steward topic status paragraphs while preserving the website's pre-existing uncommitted dependency-review additions during merge.
- Preserve external platform CI, no approval/merge, no default-branch writes, Gitea failure-log limits, opt-in advisory dependency review, and the real-Podman/adversarial/pilot gates for production draft-pr writes.

## Verification

Use RED→GREEN contract tests for version/status/commands/badges/localization, then Zola, link checks, Pagefind, browser layout/carousel/navigation checks, and independent internal review. Merge only after green gates and verify deployment and live content.
