+++
title = "Loop Engineering"
description = "Shared Loop Engineering infrastructure: durable queues, budgets, retries, structured failures, evidence-bound completion, and fail-closed verification for large campaigns."
+++

Loop Engineering is shared infrastructure, not one of the 31 catalog skills. The shared engine at `packages/core/skills/_shared/scripts/loop_engine.py` supplies durable queues, retries, budgets, and verification to [Deep Research](/topics/deep-research/) and to optional large campaign plans; small or bounded tasks stay direct.

## Queues and campaigns

Small bounded tasks stay direct. Deep Research uses run-scoped queues, while code-maintenance mutation modes create durable batches only when a validated plan sets `plan.campaign.required` for a genuinely large campaign. Queue state persists in `.omagents/loops/<skill>/tasks.json` across context clearing. `init` only creates a new queue and refuses to overwrite one; `ensure --plan` binds resume to exact plan bytes without resetting outcomes. A spent `maxAttempts` budget stops new selection until an explicit user-reviewed increase, while `maxTasks` only bounds later additions; completed evidence remains intact. `next` reads but never claims a row, so trusted mutation batches stay serialized per project root.

Structured failures distinguish `transient` from `permanent`, `interrupted`, and `cancelled`; only transient failures with a new hypothesis or evidence requeue, and a repeated failure key blocks no-progress work early. Legacy string failures still block after three total attempts. `complete --evidence` requires exact plan identity, matching result bytes, and verified same-operation evidence. `status --json` separates `noPending`, `allRowsCompleted`, and `allRowsVerified`: an empty queue, blocked rows, or `next = null` is not success; a successful evidence campaign has `allRowsVerified: true`. Shared code-maintenance tooling validates typed findings and runs declared checks with exact argv, preserved logs and hashes, and fail-closed results; lint-only evidence is not proof of behavior preservation.

The shared engine powers Deep Research run-scoped queues and the optional large-campaign queues for `refactor`, `remove-ai-slops`, and `remove-deadcode`. `tech-debt-audit` stays read-only, `github-triage` may persist a separately approved mutation manifest, and `hyperplan`, `pre-publish-review`, and `init-deep` do not create retry queues.
