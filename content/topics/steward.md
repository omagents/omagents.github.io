+++
title = "Steward"
description = "Self-hosted multi-repository maintenance agent for GitHub, Gitea, and GitLab with sandboxed Pi workers, draft change requests, and fail-closed publication."
+++

## Overview

[Steward](https://github.com/omagents/steward) is a self-hosted, single-machine maintenance agent for GitHub, Gitea, and GitLab. Configure provider URLs, types, tokens, and an explicit repository allowlist; Steward then handles issue implementation, issue reply/triage (`steward:reply`), bounded platform-CI repair, ready-for-review transitions, trusted PR/MR review, security updates, periodic janitor cleanup, and reviewed retro proposals.

**Project status:** Implemented MVP · released. Implemented MVP runtime, CLI, and offline tests; released (v0.3.1) and pre-pilot. Production draft-pr writes still require real-Podman, adversarial acceptance, and the openstor go/no-go checklist. Production draft-pr writes still require real-Podman, adversarial acceptance, and the openstor go/no-go checklist. In detail: the MVP runtime is implemented in this repository and verified by CI on every push — unit/contract tests on Python 3.12 and 3.13 with PostgreSQL, a real rootless-podman sandbox test with the delivery image, live-provider E2E against disposable Gitea 1.22.6 and GitLab CE 17.5.2, and a kind-based Helm chart E2E. Deployment is supported only through the Helm chart or docker compose (no systemd unit; `pip install` is a developer workflow). The two remaining gates for production `draft-pr` writes are the adversarial acceptance suite and the pilot go/no-go checklist in `docs/runbooks/pilot-openstor.md`. Release `v0.3.1` is the latest published release (`v0.1.0` was the first); `:latest` follows releases and `:canary` tracks `main`.

## Safety model

- **Platform CI stays external.** Steward never integrates or runs repository CI. It only pushes `steward/` branches, opens draft change requests, and reads platform check/pipeline results and available failure logs through provider APIs. Gitea does not provide failure logs in the MVP, so affected repairs stop for human review instead of guessing.
- **Untrusted worker, trusted publisher.** Pi workers run in a Podman sandbox over `--network=none` with no SCM tokens, daemon secrets, or real model keys. A daemon-side egress proxy holds upstream credentials and issues short-lived role-scoped proxy tokens.
- **Fail-closed publication.** Every push, ready transition, review, reply, and label mutation passes fresh authorization, head, diff, sanitization, and quick-action/chat-ops validation. Uncertainty stops automation instead of guessing.
- **Draft only, human merge.** Steward never approves or merges. Retro memory stays pending until a human approves it, and retro changes are limited to prompts/docs proposals and pending memory.

## Operating model

Steward defaults to API-only `observe` mode, which performs no provider, Git, label, comment, or review writes. Move a repository to `draft-pr` only after observing it and confirming repository CI, branch/tag protection, and provider credentials. Production `draft-pr` writes require the delivered container image, nested rootless Podman, and a digest-pinned worker image; `process` sandbox mode is reserved for unit tests and all-repositories observe setups.

This page is the deployment tutorial: [install](#install), [configure](#configure), [verify](#verify), [operate](#operate), [upgrade and rollback](#upgrade-and-rollback), and [troubleshooting](#troubleshooting). The [deployment runbook](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) covers the same steps with the full token-permission and platform-CI preconditions; the [onboarding checklist](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md) covers provider tokens, labels, required checks, approval-gated deployment jobs, and CI permission requirements for each repository.

## Install

Steward is distributed as **one container image**, `ghcr.io/omagents/steward`, that serves both roles: the trusted daemon (Python 3.12 + steward + rootless Podman + Git, uid 10001) and the untrusted worker (Node + Pi + Git + `socat` + the egress forwarder, which is the image's default entrypoint). The daemon runs inside its own container and launches workers with **nested rootless Podman inside the daemon container** (design spec option B). It is deployed only through the Helm chart or docker compose; there is no systemd unit, and `pip install` is a developer workflow, not a deployment.

### Prerequisites

- A Kubernetes cluster (Helm) or a Docker host (compose) whose pods/containers may run **privileged** with user namespaces. Nested rootless Podman mounts a fresh procfs/sysfs for every worker, and the kernel only allows that when the daemon container's own `/proc` and `/sys` are fully visible; the masked and read-only paths that container runtimes mount under `/proc` by default defeat it (`operation not permitted`). The chart and compose file therefore run the daemon container as `privileged: true`, while the daemon **process** still runs as the unprivileged uid/gid 10001.
- Registry egress from the daemon to `ghcr.io`, so it can pull the worker image into its nested container storage on first use, unless the `/var/lib/steward` volume is pre-seeded.
- A persistent volume for `/var/lib/steward` (state database, tickets, memory, worker storage): the chart creates a 10Gi PVC by default; compose uses the `steward-data` named volume.
- Provider tokens and a model API key, supplied as secrets (`env:NAME` references in `steward.yaml`).

### Image and tags

`ghcr.io/omagents/steward`: `:canary` tracks `main` and is published on every push (latest release `v0.3.1` published); a release (git tag `v*`) publishes `:<version>` and `:latest` together with the chart `ghcr.io/omagents/charts/steward:<version>`, and the chart is built only on release. In production, pin `agent.image` — the worker image, the same artifact as the daemon — by digest: `ghcr.io/omagents/steward@sha256:...`. The same image is used for the daemon (`image.tag` in the chart, `image:` in compose).

### One-line installer

[`deploy/install.sh`](https://github.com/omagents/steward/blob/main/deploy/install.sh) starts Steward in `observe` mode by default, which only reads from the provider and never writes to a repository. It renders `steward.yaml` and `docker-compose.yaml`, writes `.env` with mode `0600` without echoing secrets, validates the configuration, pulls the image, runs `steward db migrate`, starts the daemon with `up -d`, runs `steward doctor`, and is safe to re-run.

```bash
STEWARD_REPO_URL=... STEWARD_REPO_TOKEN=... STEWARD_MODEL_API_KEY=... curl -fsSL https://raw.githubusercontent.com/omagents/steward/main/deploy/install.sh | bash
```

Everything comes from environment variables; nothing is prompted and no secret is printed. To allow writes, re-run with `STEWARD_MODE=draft-pr STEWARD_REQUIRED_CHECKS=<check names>` (the platform CI check names that must pass) in addition to the required variables, after the pilot go/no-go checklist. Helm and docker compose remain the manual paths below.

| Variable | Required | Default | Purpose |
| --- | --- | --- | --- |
| `STEWARD_REPO_URL` | yes | — | One or more repository URLs, space-separated; each becomes a `repos[]` entry |
| `STEWARD_REPO_TOKEN` | yes | — | Provider API token; written to `.env` and referenced as `env:STEWARD_REPO_TOKEN` |
| `STEWARD_MODEL_API_KEY` | yes | — | Model upstream key; written to `.env` and referenced as `env:STEWARD_MODEL_API_KEY` |
| `STEWARD_REQUIRED_CHECKS` | with `draft-pr` | — | Space-separated platform CI check names that must pass |
| `STEWARD_MODE` | no | `observe` | `observe` or `draft-pr` |
| `STEWARD_PROVIDER` | no | `github` | `github`, `gitea`, or `gitlab` |
| `STEWARD_PROVIDER_URL` | no | public instance of the provider type (e.g. `https://github.com`) | Provider base URL; for Gitea the default is only the placeholder `https://gitea.example.com`, so set it explicitly |
| `STEWARD_IMAGE` | no | `ghcr.io/omagents/steward:canary` | Delivery image used for both the daemon and its workers |
| `STEWARD_INSTALL_DIR` | no | `./steward` | Directory that receives `steward.yaml`, `docker-compose.yaml`, and `.env` |
| `STEWARD_NO_START` | no | unset | `1` renders the files and exits without running any docker command |
| `STEWARD_MODEL_UPSTREAM_URL` | no | `https://api.openai.com` | `egress_proxy.model_upstream_url` |
| `STEWARD_API_PROTOCOL` | no | `openai-responses` | `agent.api_protocol` |
| `STEWARD_MODEL` | no | `gpt-5.4` | `agent.model` |
| `STEWARD_AGENT_PROVIDER` | no | `openai` | `agent.provider` |
| `STEWARD_LOG_LEVEL` | no | `info` | `server.log_level` |

### With Helm

The chart is published as an OCI artifact only on release (`ghcr.io/omagents/charts/steward:<version>`). Install it with a `values.yaml` that provides the daemon configuration, the secrets it references, and the persistent volume:

```bash
helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <v> -f values.yaml
kubectl get pods -l app.kubernetes.io/name=steward
kubectl exec deploy/steward -c steward -- steward doctor --config /etc/steward/steward.yaml
```

Minimal `values.yaml` (defaults in [`charts/steward/values.yaml`](https://github.com/omagents/steward/blob/main/charts/steward/values.yaml)):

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

What the chart deploys:

- A `ConfigMap` holding `config` verbatim as `steward.yaml`, mounted read-only at `/etc/steward/steward.yaml`; `secrets` is rendered as a `Secret` (or reuse your own with `existingSecret`) and injected into the container environment, which is what `env:NAME` references in `config` resolve against.
- A `PersistentVolumeClaim` (`persistence`, 10Gi by default, `ReadWriteOnce`) mounted at `/var/lib/steward`.
- A `Deployment` with exactly one replica (`Recreate`) — the daemon holds a single-writer lock over its state — plus a `db-migrate` initContainer that runs `steward db migrate --config /etc/steward/steward.yaml` on every start, so the daemon and `doctor` always find a migrated schema.
- The container command `steward run --config /etc/steward/steward.yaml` (the image's default entrypoint is the worker role), with `automountServiceAccountToken: false`.

### With docker compose

[`deploy/compose/docker-compose.yaml`](https://github.com/omagents/steward/blob/main/deploy/compose/docker-compose.yaml) is the complete compose model: the same image, `command: steward run --config /etc/steward/steward.yaml`, `STEWARD_CONFIG=/etc/steward/steward.yaml`, an optional `.env` file for the secrets that `steward.yaml` references as `env:NAME`, `./steward.yaml` mounted read-only at `/etc/steward/steward.yaml`, the named volume `steward-data` at `/var/lib/steward`, `shm_size: 256m`, and `privileged: true`.

```bash
mkdir -p ~/steward && cd ~/steward
curl -fsSLO https://raw.githubusercontent.com/omagents/steward/main/deploy/compose/docker-compose.yaml
# Pin the image digest for production: edit `image:` in docker-compose.yaml.
# Create ./steward.yaml (see Configure below) and .env with the env:NAME secrets:
#   STEWARD_GITHUB_TOKEN=...
#   STEWARD_MODEL_API_KEY=...
docker compose up -d
docker compose exec steward steward db migrate --config /etc/steward/steward.yaml
docker compose exec steward steward doctor --config /etc/steward/steward.yaml
```

Compose has no initContainer, so run `steward db migrate` yourself before `doctor`; if the running daemon momentarily holds the writer lock, the command reports a lock error and you simply retry.

### Security context requirements

The daemon container runs `privileged: true` (chart `securityProfile: privileged`, compose `privileged: true`) with `allowPrivilegeEscalation: true` and the `SYS_ADMIN` capability. The reason is the nested runtime, not the daemon: rootless Podman must mount a fresh procfs and sysfs for each worker and write `ping_group_range` under `/proc/sys`, and the kernel refuses those mounts when the daemon container's own `/proc` has masked or read-only sub-mounts — the default in containerd and Docker — which surfaces as `operation not permitted` (observed on kind with both `crun` and `runc`). The chart's `securityProfile: restricted` exists only for runtimes whose pods have no masked or read-only `/proc` paths.

What stays isolated:

- The daemon **process** never runs as root: the pod security context is `runAsNonRoot: true` with uid/gid 10001 (`fsGroup` 10001), and the image's `steward` user owns the state volume.
- Worker containers inherit none of the daemon's privileges: they run through nested rootless Podman with `--network=none`, a separate user namespace, no SCM token, no daemon secrets, and no real model key — only the task workspace and the egress Unix socket are mounted, and every model call carries a short-lived proxy token.
- The daemon pod does not mount a service-account token (`automountServiceAccountToken: false`); only the trusted, daemon-side Publisher pushes branches or calls provider write APIs.

## Configure

The daemon configuration is a single `steward.yaml` (`version: 1`; see [`config/steward.example.yaml`](https://github.com/omagents/steward/blob/main/config/steward.example.yaml)). In the chart it is the `config` value (rendered into a ConfigMap); with compose it is `./steward.yaml`. Inside the container the state paths must live on the persistent volume (`/var/lib/steward/...`), not under a home directory.

Secrets are referenced, never inlined: `env:NAME` reads a container environment variable (Helm `secrets`/`existingSecret`, compose `.env`), `file:/path` reads a file inside the container, and a literal value is accepted only with a warning. Non-loopback provider and upstream URLs must use HTTPS and must not embed credentials.

```yaml
version: 1

server:
  name: steward
  state_dir: /var/lib/steward/state   # tickets, memory, SQLite database, worker storage, writer lock
  poll_interval_seconds: 60
  log_level: info

storage:
  backend: sqlite                      # sqlite (default) or postgres
  sqlite_path: /var/lib/steward/state/state.db
  # postgres_dsn: env:STEWARD_DATABASE_URL   # required when backend is postgres

providers:                             # github | gitea | gitlab
  - name: github
    type: github
    url: https://github.com
    auth_type: token                   # token (all providers) or github_app (GitHub only)
    token: env:STEWARD_GITHUB_TOKEN
    # auth_type: github_app
    # app_id: 123456
    # installation_id: 789012
    # private_key: file:/etc/steward/github-app.pem
  - name: gitea
    type: gitea
    url: https://gitea.example.com
    token: env:STEWARD_GITEA_TOKEN
    wip_prefixes: ["WIP: ", "[WIP] "]  # must match the server-side WORK_IN_PROGRESS_PREFIXES
  - name: gitlab
    type: gitlab
    url: https://gitlab.example.com
    token: env:STEWARD_GITLAB_TOKEN

agent:
  runtime: pi-rpc
  sandbox: podman                      # required for every draft-pr repository; process is observe/tests only
  image: ghcr.io/omagents/steward@sha256:<digest>   # the delivery image itself; pin the digest
  container_uid: 10001
  container_gid: 10001
  container_socket_path: /var/lib/steward/state/run/egress.sock   # where workers reach the egress proxy
  provider: openai                     # upstream/auth provider
  api_protocol: openai-responses       # openai-completions | openai-responses | anthropic-messages
  model: gpt-5.4
  model_proxy_url: http://127.0.0.1:18765   # in-container forwarder; origin only, no /v1 suffix
  proxy_token_ttl_seconds: 3600        # workers only ever hold a short-lived proxy token
  max_patch_bytes: 2097152
  max_worker_output_bytes: 8388608
  timeout_seconds: 3600

egress_proxy:
  socket_path: /var/lib/steward/state/run/egress.sock   # created by the daemon next to the state
  model_upstream_url: https://api.openai.com             # origin only
  model_upstream_token: env:STEWARD_MODEL_API_KEY
  model_auth_header: Authorization      # Authorization or x-api-key
  max_requests_per_task: 100
  max_total_tokens_per_task: 500000
  max_response_bytes_per_task: 16777216
  model_allowed_methods_paths:
    - [POST, /v1/chat/completions]
    - [POST, /v1/responses]
    - [POST, /v1/messages]
  osv_upstream_url: https://api.osv.dev
  osv_proxy_prefix: /osv
  osv_allowed_methods_paths:
    - [POST, /v1/query]
    - [POST, /v1/querybatch]
    - [GET, /v1/vulns/*]
  allowed_routes: [model, osv]          # inference and OSV only

retro:
  enabled: false                        # when true, target_repo must be a configured repository key
  target_repo: ""
  interval_days: 7

repos:
  - url: https://github.com/openstor/openstor   # host must match the named provider
    provider: github
    language: go
    mode: observe                       # observe | draft-pr; start with observe
    required_checks: [test]             # draft-pr requires non-empty required_checks (or allow_empty_required_checks: true)
    approval_gated_checks: []           # human-approved deployment/secret jobs; must not overlap required_checks
    non_blocking_checks: []             # informational checks; must not overlap required_checks
    review: false                       # default off; only steward/ branches and allowed_authors, never forks
    review_draft: false
    allowed_authors: []                 # e.g. [duanhongyi]
    security:                           # OSV security updates
      ecosystem: none                   # go | python | node | helm | docker | none
      feeds: [osv]
      interval_hours: 168
    janitor: false                      # periodic small refactors
    janitor_interval_hours: 168
    protected_paths: []
```

Key rules the loader enforces (`src/steward/config.py`): `version` must be `1`; `providers[].type` is one of `github`, `gitea`, `gitlab`; `auth_type` is `token` for every provider and `github_app` only for GitHub (which then needs `app_id`, `installation_id`, and `private_key`); `repos[].provider` must name a configured provider and the repository host must match it; `mode` is `observe` or `draft-pr`, and `draft-pr` requires `agent.sandbox: podman` and non-empty `required_checks` unless `allow_empty_required_checks: true`; `agent.sandbox` is `podman` or `process`; `agent.api_protocol` is one of the three values above; `egress_proxy.socket_path`, `model_upstream_url`, and `model_upstream_token` are required; `storage.backend` is `sqlite` or `postgres` (the latter needs `postgres_dsn`); `retro.enabled` requires `retro.target_repo` to be a configured repository key; and unknown keys at any level are rejected. `agent.image` without a `@sha256:` digest, and literal secrets, load with a warning.

Validate before starting:

```bash
steward validate-config --config /etc/steward/steward.yaml
```

It prints every warning and then `configuration valid: <n> provider(s), <m> repositor(y/ies)`, or exits 1 with the first `config error`.

## Verify

Run `steward doctor` inside the daemon container — `kubectl exec deploy/steward -c steward -- steward doctor --config /etc/steward/steward.yaml` with Helm, `docker compose exec steward steward doctor --config /etc/steward/steward.yaml` with compose — after `steward db migrate`. It exits 0 only when every check passes and prints one line per check:

- **Schema migration state** — `database schema version <n> is current`, or `database schema is not migrated ...; run `steward db migrate`` (the check itself never runs DDL).
- **Provider authentication** — each provider token is verified with the platform (`provider <name>: authenticated as <login>`); GitHub App authentication resolves the installation's bot identity.
- **Repository probes** — each `repos[]` entry is probed through the provider API: repository metadata, check/status/log reading (GitHub: `check-runs`, commit statuses, Actions runs; a 403 on `check-runs` fails the check for private repositories), the default Actions workflow permissions on GitHub, and protected tags on GitLab. Warnings mark anything the API could not verify.
- **Pi CLI isolation flags in the pinned worker image** — `podman run --rm --network=none <agent.image> pi --help` is executed through the nested rootless runtime (this pulls the worker image on first use) and the output must contain the mandatory flags (`--mode`, `--no-session`, `--no-context-files`, `--no-extensions`, `--no-skills`, `--tools`).
- **Model proxy smoke check** — a temporary egress proxy is started on its own socket next to `egress_proxy.socket_path`, a proxy token is issued and revoked, and the socket is removed; the real model key is never sent upstream by `doctor`.
- **Retro note** — when `retro.enabled` is set, a reminder that the target repository's required checks must run on draft change requests.

An observe-only configuration with `agent.sandbox: process` skips the Podman/Pi checks.

## Operate

The daemon is `steward run --config /etc/steward/steward.yaml` (the chart and compose both start it); `steward run --once` runs a single poll and prints a JSON summary. All commands below take `--config <path>` (also from `STEWARD_CONFIG`) and run inside the container via `kubectl exec` or `docker compose exec`.

```bash
steward ticket list --config /etc/steward/steward.yaml        # work key, kind, status, attempt, reset generation
steward scan --once --kind issue --config /etc/steward/steward.yaml   # read-only: lists candidate work, no provider writes
```

- `steward ticket list` shows every ticket with its status (`needs_human`, `superseded`, `waiting_ci`, ...), the attempt and reset generation, and the verdict for dependency-review tickets.
- `steward scan [--once] [--kind issue|reply|ci-fix|ready|review|dep-review|janitor|security|retro]` reads the configured providers and prints a JSON list of candidate work items plus errors; it writes nothing to the platform or the ticket store.
- Stopped work needs an explicit operator reset: `steward ticket reset --work-key <key> --config ...` (add `--adopt-head <sha>` when the live branch head differs from the last published head, or `--reopen-closed-cr` to re-implement after a closed-but-unmerged change request), and `steward ticket adopt-head --repo <repo_key> --cr <n> --sha <sha> --config ...` to record a human push. The [deployment runbook](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) documents the exact rules (`steward:needs-human`/`steward:skip` must be removed first, active tickets cannot be reset, merged change requests are never reopened).
- Retro memory is data, not authority: `steward memory list --pending`, `steward memory approve --id <id>`, `steward memory reject --id <id>`, `steward memory search <query>`, and `steward memory export --dir <dir>`; only approved entries are injected into prompts. `steward retro --once` runs one retro cycle. The [retro runbook](https://github.com/omagents/steward/blob/main/docs/runbooks/retro-and-evolution.md) covers the review flow.
- `steward run --once`, `steward retro --once`, and `steward db migrate` take the daemon's single-writer lock (`steward.lock` in `state_dir`). Do not run them while the daemon is mid-cycle: scale the Deployment to zero (`kubectl scale deployment/steward --replicas=0`) or `docker compose stop steward` first, then restore it.

Where things live:

- Daemon output goes to the container's stdout/stderr: `kubectl logs -f deploy/steward` or `docker compose logs -f steward`. There is no separate daemon log file.
- Everything persistent is on the `/var/lib/steward` volume: `server.state_dir` (the SQLite database, tickets, memory, the writer lock, the egress socket, and per-repository worker workspaces with their task artifacts), the nested container storage for worker images, and — with PostgreSQL — only the state database moves to `storage.postgres_dsn`.
- Start new repositories in `mode: observe`, confirm `steward scan --once` and a full poll cycle in the logs, then switch to `draft-pr` as described in the [pilot runbook](https://github.com/omagents/steward/blob/main/docs/runbooks/pilot-openstor.md).

## Upgrade and rollback

- **Helm.** Pin the chart version and bump it deliberately: `helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <new-v> -f values.yaml` (also update `image.tag` and the `agent.image` digest). The `db-migrate` initContainer runs on every start. Roll back with `helm history steward` and `helm rollback steward <revision>`; to stop without losing state, `kubectl scale deployment/steward --replicas=0` (the PVC is kept).
- **docker compose.** Change `image:` to the new digest-pinned release and run `docker compose up -d`, then `docker compose exec steward steward db migrate --config /etc/steward/steward.yaml`. Roll back by restoring the previous image digest and running `docker compose up -d` again; `docker compose stop steward` stops the daemon and keeps the `steward-data` volume.
- **Worker image.** `agent.image` is upgraded and rolled back independently by pointing it at the new or previous digest and restarting the daemon; the daemon pulls it into the nested storage on first use.
- **Emergency stop.** Set every repository to `mode: observe` and restart, or remove the repository from `repos`; label an issue or change request `steward:skip` or `steward:needs-human` to stop work on it. Rotating a token means updating the chart `secrets`/`existingSecret` or the compose `.env` and restarting.

## Troubleshooting

- **Nested Podman fails with `operation not permitted` when mounting `/proc` or `/sys`.** The daemon container is not privileged enough for the nested runtime: the kernel only lets rootless Podman mount a fresh procfs/sysfs when the daemon container's own `/proc` and `/sys` are fully visible. Keep the chart's `securityProfile: privileged` (`privileged: true`, `allowPrivilegeEscalation: true`, `SYS_ADMIN`) and the compose file's `privileged: true`; only `securityProfile: restricted` on a runtime whose pods have no masked or read-only `/proc` paths is an alternative. `doctor` fails closed at the Pi CLI check in this state.
- **The worker image cannot be pulled (`doctor` reports `could not run 'pi --help' inside the pinned image`, or the nested pull is denied).** The daemon needs egress to `ghcr.io`, and the `ghcr.io/omagents/steward` package must be readable by the puller: an anonymous pull fails on a private package. Either make the package public (or pre-seed the image into the `/var/lib/steward` volume), and for the daemon pod's own image configure `image.pullSecrets` in the chart. Verify with `kubectl exec deploy/steward -c steward -- podman pull <agent.image>`.
- **GitLab `/-/readiness` or `/-/health` returns 403 from another host.** GitLab restricts its readiness/health endpoints to `127.0.0.0/8` by default; a probe from another address must be allowed with `gitlab_rails['monitoring_whitelist']` in `gitlab.rb`. This affects your own GitLab monitoring, not Steward's API calls (which use `/api/v4` with the token).
- **`database schema is not migrated ... run `steward db migrate`` from `doctor` or `scan`.** The schema is behind: with the chart the `db-migrate` initContainer applies it on every start (check `kubectl logs <pod> -c db-migrate`); with compose run `docker compose exec steward steward db migrate --config /etc/steward/steward.yaml` and retry if it reports a lock error while the daemon is mid-cycle. `doctor` and `scan` never migrate by themselves.
- **GitLab change-request diffs or pipelines are missing right after a push.** GitLab computes MR diffs and the head-pipeline association asynchronously (Sidekiq): the diffs endpoint may briefly answer 500 or return no entries, and `head_pipeline` may be unset for a moment. A bounded wait and retry is normal; Steward fails closed on a collapsed or too-large diff rather than guessing.
- **`lock error` from `steward run --once`, `steward retro --once`, or `steward db migrate`.** Another process holds the single-writer lock. Stop the daemon (`kubectl scale deployment/steward --replicas=0` or `docker compose stop steward`), run the command, then restore the daemon.
- **`config error` on start.** The loader rejects unknown keys, non-HTTPS non-loopback URLs, credentials embedded in URLs, `env:NAME` references whose variable is unset, and `draft-pr` repositories without `agent.sandbox: podman` or without `required_checks`. Run `steward validate-config --config /etc/steward/steward.yaml` for the exact message.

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

## Status report sink

Steward can keep an operator-facing status issue up to date in a dedicated status repository. Reporting is outbound only: Steward rewrites one overview issue and opens one tracking issue per item that needs a human, and never reads comments or commands back.

```yaml
status_reports:
  drycc-status:
    provider: github                # provider name, as in repos[]
    repo: https://github.com/drycc/steward-status
    issue_title: Steward status     # default
    min_interval_seconds: 300       # minimum seconds between overview rewrites
    # webhook:                      # optional chat sink; absent = disabled
    #   url: env:STEWARD_STATUS_WEBHOOK_URL   # secret reference; https for non-loopback hosts, no redirects
    #   format: slack               # slack (default) | json
    #   events: [overview, track_open, track_close]   # default: all three

repos:
  - url: https://github.com/drycc/steward-status
    provider: github
    mode: draft-pr                  # status repository; not scanned, runs no workers
  - url: https://github.com/drycc/builder
    provider: github
    mode: observe
    status_report: drycc-status     # report this repository under this alias
```

- `status_reports` aliases are keyed by provider **name** (unlike `dependency_bots`, which is keyed by provider type). Every alias must be referenced by at least one repository; an alias no repository references is rejected at load time.
- The status repository must be an allowlisted `draft-pr` repository. It is exempt from the worker-safety requirements (`required_checks`, `agent.sandbox: podman`) and must not carry maintenance settings (`review`, `janitor`, `security.ecosystem`, `dependency_review`).
- Audience policy: the status repository's readership must be at least as restricted as every repository reported into it. Reports contain repository names, ticket kinds and statuses, links, and sanitized titles and reasons — never secrets.
- Behaviour: overview rewrites happen only when reportable state changed and at most once per `min_interval_seconds`. A tracking issue is titled `[needs human] ...`, closes when the item no longer needs a human, and is not reopened after a human closes it. `steward status [--alias <name>] [--json]` renders the report read-only; `steward doctor` lists each alias with its overview issue state.
- Optional chat webhook: `status_reports.<alias>.webhook` posts one message per state change (`overview`, `track_open`, `track_close`) to a Slack-compatible (`format: slack`, default) or generic JSON endpoint. Events are delivered at most once and never for an issue a human closed; payloads carry only repository keys, counts, links and close reasons — never issue titles or ticket reasons. The URL is a secret (`env:`/`file:` recommended; HTTPS for non-loopback hosts, no redirects, 10 s timeout) and only the daemon calls it. The same audience policy applies to the chat channel.

## Documentation and repository

- [Steward repository](https://github.com/omagents/steward)
- [README and minimal configuration](https://github.com/omagents/steward/blob/main/README.md)
- [Design spec](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [Implementation plan](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [Deployment runbook](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) and [repository onboarding checklist](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [openstor pilot go/no-go checklist](https://github.com/omagents/steward/blob/main/docs/runbooks/pilot-openstor.md) and [provider live E2E runbook](https://github.com/omagents/steward/blob/main/docs/runbooks/provider-e2e.md)
- [Contributing](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) and [security policy](https://github.com/omagents/steward/blob/main/SECURITY.md)
