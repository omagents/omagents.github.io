+++
title = "Skills and routing"
description = "The shared 31-skill catalog, language-neutral descriptions, host-specific rendering, and compact guided routing."
+++

## Language-Neutral Skill Routing

All 31 skills keep the same capability boundaries on every host; no locale-suffixed skill documents or language-specific catalog variants exist. Core applies one effective-description overlay before discovery and rendering while preserving upstream Superpowers bodies and resources; contributors never edit `node_modules/superpowers`. Every effective description must use the declared `Use`/`Trigger` grammar and fit within 320 JavaScript UTF-16 code units.

The [routing and evidence guide](https://github.com/omagents/omagents/blob/main/docs/skill-routing.md) separates structural Office edits (`officecli`) from explicit Python workflows or unsupported evaluation (`agents-python-tools`), read-only audits from refactoring/deletion/cleanup, requirements discovery from planning and execution, review requests from received feedback, release gates from completion checks, and code debugging from Superpowers session diagnosis.

Static corpus validation checks declarations, not model behavior, and does not by itself prove causal routing improvements; live observations require fresh sessions, actual skill-load events, and active path/hash evidence (see the routing and evidence guide for the evidence standard and incident record). Pi shadow warnings mean the Core copy is inactive—not that the winning user copy is missing or stale—and never authorize user-skill mutation.

## Built-in Skills and Diagnostics

The 16 OmAgents skills are:

`deep-research`, `privilege-escalation`, `agents-python-tools`, `markitdown-converter`, `officecli`, `playwright-web-scraping`, `init-deep`, `remove-ai-slops`, `remove-deadcode`, `github-triage`, `tech-debt-audit`, `ast-grep`, `work-with-pr`, `pre-publish-review`, `hyperplan`, and `refactor`.

Diagnostics use deterministic standalone doctor/health CLIs: `omagents-doctor` for OpenCode, `omagents-codex-doctor` for Codex, `omagents-dsh-doctor` for DSH, and `omagents-pi-doctor` for Pi. They are read-only and offline by default, `--json` emits structured health output, and DSH also accepts `--runtime-health <path>` for exported native health. Every report's `health` map uses `ready`/`degraded`/`unknown` with bounded `code`/`reason`/`remediation` diagnostics; unproven capabilities stay `unknown`, and health/doctor text removes physical paths, URIs, and credential values. Pi exposes the same map through `parallel_status`, while DSH includes it in `parallel_status` and `/ps`; no model-invocable diagnostic skill is required. Native background execution, `/ps`, `parallel_status`, `cancel_task`, the shared `lsp` tool, and codegraph through MCP remain available directly without a dedicated routing skill.

Superpowers contributes 15 additional process skills. Core renders shared skills for `opencode-v1`, `opencode-v2`, `codex`, `dsh`, and `pi`, using complete host-specific overrides where control flow differs. For Superpowers skills, every `docs/superpowers` documentation root is rendered as `docs`, preserving all following directories (for example, `docs/specs/` and `docs/plans/`). Every rendered Superpowers skill also carries a documentation-path note: a legacy pre-flattening tree in a project is read-only history, so new documents always go under the flattened `docs/` paths. Existing documents are never migrated, moved, or deleted automatically. OpenCode V2, DSH, and Pi use native `subagent` semantics without a `background` argument.

For the built-in MCP server catalog (`agentmemory`, `codegraph`, `context7`, `websearch`, `keenable`, `youdotcom`, and `github`/`grep_app`), Search Proxy failover, and optional provider keys, see [MCP servers and search](/topics/mcp/). User-defined MCP configuration takes precedence over built-in registrations.
