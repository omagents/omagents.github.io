+++
title = "Steward"
description = "Self-hosted multi-repository maintenance agent for GitHub, Gitea, and GitLab with sandboxed Pi workers, draft change requests, and fail-closed publication."
+++

## Overview

[Steward](https://github.com/omagents/steward) is a self-hosted, single-machine maintenance agent for GitHub, Gitea, and GitLab. Configure provider URLs, types, tokens, and an explicit repository allowlist; Steward then handles issue implementation, issue reply/triage (`steward:reply`), bounded platform-CI repair, ready-for-review transitions, trusted PR/MR review, security updates, periodic janitor cleanup, and reviewed retro proposals.

**Project status:** Implemented MVP · unreleased. Implemented MVP runtime, CLI, and offline tests; unreleased and pre-pilot. Production draft-pr writes still require real-Podman, adversarial acceptance, and the openstor go/no-go checklist.

## Safety model

- **Platform CI stays external.** Steward never integrates or runs repository CI. It only pushes `steward/` branches, opens draft change requests, and reads platform check/pipeline results and available failure logs through provider APIs. Gitea does not provide failure logs in the MVP, so affected repairs stop for human review instead of guessing.
- **Untrusted worker, trusted publisher.** Pi workers run in a Podman sandbox over `--network=none` with no SCM tokens, daemon secrets, or real model keys. A daemon-side egress proxy holds upstream credentials and issues short-lived role-scoped proxy tokens.
- **Fail-closed publication.** Every push, ready transition, review, reply, and label mutation passes fresh authorization, head, diff, sanitization, and quick-action/chat-ops validation. Uncertainty stops automation instead of guessing.
- **Draft only, human merge.** Steward never approves or merges. Retro memory stays pending until a human approves it, and retro changes are limited to prompts/docs proposals and pending memory.

## Operating model

Steward defaults to API-only `observe` mode, which performs no provider, Git, label, comment, or review writes. Move a repository to `draft-pr` only after observing it and confirming repository CI, branch/tag protection, and provider credentials. Production `draft-pr` writes require Linux, Podman, and a pinned worker image digest; `process` sandbox mode is reserved for unit tests and all-repositories observe setups.

The deployment runbook covers the systemd service, configuration, `doctor` checks, PostgreSQL option, and rollback. The onboarding checklist covers provider tokens, labels, required checks, approval-gated deployment jobs, and CI permission requirements.

## Documentation and repository

- [Steward repository](https://github.com/omagents/steward)
- [README and minimal configuration](https://github.com/omagents/steward/blob/main/README.md)
- [Design spec](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [Implementation plan](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [Deployment runbook](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) and [repository onboarding checklist](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [Contributing](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) and [security policy](https://github.com/omagents/steward/blob/main/SECURITY.md)
