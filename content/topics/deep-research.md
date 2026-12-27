+++
title = "Deep Research and loop engineering"
description = "Run-scoped queues, adaptive research modes, lease-safe dispatch, evidence audits, trusted research tools, and Jinja2 reports."
+++

## Loop Engineering and Deep Research

Small bounded tasks stay direct. Deep Research uses run-scoped queues, while code-maintenance mutation modes create durable batches only when a validated plan sets `plan.campaign.required` for a genuinely large campaign. Queue state persists in `.omagents/loops/<skill>/tasks.json` across context clearing. `init` only creates a new queue and refuses to overwrite one; `ensure --plan` binds resume to exact plan bytes without resetting outcomes. A spent `maxAttempts` budget stops new selection until an explicit user-reviewed increase, while `maxTasks` only bounds later additions; completed evidence remains intact. `next` reads but never claims a row, so trusted mutation batches stay serialized per project root.

Structured failures distinguish `transient` from `permanent`, `interrupted`, and `cancelled`; only transient failures with a new hypothesis or evidence requeue, and a repeated failure key blocks no-progress work early. Legacy string failures still block after three total attempts. `complete --evidence` requires exact plan identity, matching result bytes, and verified same-operation evidence. `status --json` separates `noPending`, `allRowsCompleted`, and `allRowsVerified`: an empty queue, blocked rows, or `next = null` is not success; a successful evidence campaign has `allRowsVerified: true`. Shared code-maintenance tooling validates typed findings and runs declared checks with exact argv, preserved logs and hashes, and fail-closed results; lint-only evidence is not proof of behavior preservation.

Deep Research uses `--workspace <dir>` only for public deliverables. Plans, raw findings, checkpoints, derived artifacts, provenance, and run-scoped queues live under `.omagents/deep-research/<run-id>/`. New runs reject a workspace that would contain that internal state; legacy workspaces remain readable and resumable without automatic migration. Jinja2 templates live in `packages/core/skills/deep-research/templates/`; there is no root-level `templates/` directory.

### Adaptive Research Modes and Evidence

`--mode auto` selects `quick` for explicit `quick`/`brief`/`simple`/`fact[-\s]?check` requests, `deep` for explicit `deep dive`/`exhaustive`/`comprehensive`/`multi[-\s]round`/`full research` requests, and `standard` otherwise; an explicit mode always wins. Every mode has hard, validated budgets:

| Budget                          | `quick` | `standard` |  `deep` |
| :------------------------------ | ------: | ---------: | ------: |
| Items / initial tasks           |   1 / 1 |      6 / 6 | 24 / 24 |
| Sources per task                |       2 |          4 |       8 |
| Concurrent children             |       1 |          3 |       6 |
| Search / fetch calls per task   |   3 / 2 |      8 / 6 | 16 / 12 |
| Seconds per evidence assignment |     300 |      1,800 |   7,200 |
| Default gap rounds              |       0 |          1 |       3 |

Landscape discovery and current-year search guidance run only when the query needs discovery or currency; quick never starts discovery automatically. `--discover` forces discovery and `--skip-pre-research` suppresses it. Stable historical or architectural questions do not gain an automatic year filter.

Dispatch leases retain task, attempt, dispatch, and native-job identity so resume returns the existing lease instead of redispatching duplicate work. Only an observed authoritative `failed`, `interrupted`, or `cancelled` outcome can be explicitly requeued, with a new dispatch ID and incremented attempt; `completed` and `no_evidence` are not failed work.

A task completes only with source-backed usable evidence or an explicit `no_evidence` outcome containing attempted queries, a reason, and validated search/fetch/elapsed `usage` within budget. A deterministic audit checks evidence before synthesis, and final validation checks citations, required sections, chart blocks, and checkpoint/run identity afterward. The parent model—not string comparison—judges semantic conflicts, source independence, and additional gaps.

### Trusted Research Dispatch

Pi also exposes the trusted research path as native tools: `research_create_run` registers an exact run identity inside the current project root, `research_seal_run` seals the canonical plan bytes, `research_dispatch` starts one immutable action on a keyed background child, and `research_status` reads registration and attempt state without starting work. Completion export revalidates findings and evidence before trusted ingestion records a typed result with a deterministic artifact identity; a repeated dispatch reuses its original attempt, and only an authoritative terminal outcome can open a new generation. OpenCode and DSH expose `research_dispatch` only as an explicit `unsupported` capability, because their model-invoked subagent surfaces cannot prove the durable pre-start barrier; the ordinary deep-research workflow above is unchanged.

Trusted registered reads are Linux-only where they pin evidence and sealed plan bytes through descriptor-relative ancestor reads: the JavaScript reader requires Linux `/proc/self/fd`, and Python registered reads fail closed where ancestor pinning is unavailable, including Windows. On macOS and Windows the trusted registered path therefore returns `unsupported`; registration/status can still report existing state, but completion ingestion that needs a pinned read stays unavailable. Legacy non-registered deep-research keeps its single-FD fallback and is unchanged.
