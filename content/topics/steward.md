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

Steward defaults to API-only `observe` mode, which performs no provider, Git, label, comment, or review writes. Move a repository to `draft-pr` only after observing it and confirming repository CI, branch/tag protection, and provider credentials. Production `draft-pr` writes require the delivered container image, nested rootless Podman, and a digest-pinned worker image; `process` sandbox mode is reserved for unit tests and all-repositories observe setups.

The deployment runbook covers the Helm chart and docker compose deployment, configuration, `doctor` checks, PostgreSQL option, and rollback. The onboarding checklist covers provider tokens, labels, required checks, approval-gated deployment jobs, and CI permission requirements.

## Deployment

Steward is distributed as **one container image**, `ghcr.io/omagents/steward`, that serves both roles: the trusted daemon (Python 3.12 + steward + rootless Podman + Git, uid 10001) and the untrusted worker (Node + Pi + Git + `socat` + the egress forwarder, which is the image's default entrypoint). The daemon runs inside its own container and launches workers with **nested rootless Podman inside the daemon container** (design spec option B). It is deployed only through the Helm chart or docker compose; there is no systemd unit, and `pip install` is a developer workflow, not a deployment.

**Image tags:** every push to `main` publishes `ghcr.io/omagents/steward:canary`; a release (git tag `v*`) publishes `ghcr.io/omagents/steward:<version>` and `:latest` plus the chart `ghcr.io/omagents/charts/steward:<version>`. The chart is built only on release. Production pins `agent.image` (the worker image — the same artifact) by digest: `ghcr.io/omagents/steward@sha256:...`.

### Helm chart

```bash
helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <v> -f values.yaml
kubectl logs -f deploy/steward
```

Minimal `values.yaml` (defaults in `charts/steward/values.yaml`):

```yaml
image:
  repository: ghcr.io/omagents/steward
  tag: <v>                       # release version; :canary tracks main
config: |                        # rendered verbatim into a ConfigMap at /etc/steward/steward.yaml
  version: 1
  server:
    state_dir: /var/lib/steward/state
  storage:
    backend: sqlite
    sqlite_path: /var/lib/steward/state/state.db
  providers: []
  agent:
    sandbox: podman
    image: ghcr.io/omagents/steward@sha256:<digest>   # same image as the daemon; pinned by digest
  repos: []
secrets:                         # referenced from config as env:NAME (or use existingSecret)
  STEWARD_MODEL_API_KEY: ...
persistence:
  enabled: true
  size: 10Gi
```

### docker compose

```bash
docker compose -f deploy/compose/docker-compose.yaml up -d
```

The compose file mounts `./steward.yaml` read-only at `/etc/steward/steward.yaml`, reads secrets from `.env` (for `env:NAME` references), and keeps state in the `steward-data` volume at `/var/lib/steward`. Pin the image digest in production.

### Security context (option B)

Nested rootless Podman requires the daemon container to run `privileged: true` so it can host nested containers with fully visible `/proc`. The daemon process still runs as uid/gid 10001; worker containers remain separately namespaced with `--network=none` and no SCM or daemon secrets. The chart and Compose file use this privileged default. This delivery packaging does not remove the production acceptance and openstor pilot gates.

## Dependency-update compatibility review

Steward can review dependency-upgrade change requests opened by bot accounts such as Dependabot or Renovate. The feature is opt-in and disabled by default. When it is enabled for a repository, Steward selects open, unmerged, non-fork change requests whose author is in the configured bot list and, for change requests that touch only dependency manifests and lockfiles, produces an evidence-based `compatible` / `incompatible` / `unverifiable` verdict. The evidence is deterministic: alignment groups and engine/peer-dependency constraints checked by the daemon, plus the manifest and lockfile diff. Release notes are not evidence.

Configuration keys:

- `dependency_bots` — top-level bot author lists, declared once and referenced by name. Each alias is keyed by provider **type** (`github`, `gitea`, `gitlab`) because bot login names differ per platform. An alias with no list for a referencing repository's provider type fails at load time, and an alias that no repository references is rejected as dead configuration.
- `dependency_review.enabled` — `false` by default. Enabling it requires `review: true` on the same repository.
- `dependency_review.authors` — an alias from `dependency_bots`, or an inline non-empty list of bot logins for a single-repository deployment.
- `dependency_review.post_comment` — `false` by default: the verdict is stored on the local ticket only. When `true`, it is posted as one review comment.
- `dependency_review.groups` — alignment and constraint rules. Each group has `name` (unique within the repository), `packages` (exact package identifiers, no globs), `require_aligned: true` (every package must resolve to one version across the changed manifests), and an optional `engines` mapping from engine key to a package in the same group.
- `dependency_review.max_manifest_paths` (default `20`) and `dependency_review.max_manifest_bytes` (default `1048576`) — refuse classification above this many changed manifest paths, and refuse to read a manifest above this byte cap.

The verdict is advisory and never approves or merges a change request. Steward never authors lockfiles; they arrive inside the change request. The bot list is separate from `allowed_authors`, which authorizes ordinary review of arbitrary diffs — do not add bot accounts to `allowed_authors`. Dependency review never adds or removes labels, and forks and non-bot authors are never reviewed by this path.

## Documentation and repository

- [Steward repository](https://github.com/omagents/steward)
- [README and minimal configuration](https://github.com/omagents/steward/blob/main/README.md)
- [Design spec](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [Implementation plan](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [Deployment runbook](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) and [repository onboarding checklist](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [Contributing](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) and [security policy](https://github.com/omagents/steward/blob/main/SECURITY.md)
