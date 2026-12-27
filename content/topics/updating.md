+++
title = "Updating and configuration"
description = "Understand host update rules, prompt-cache placement, on-demand loading, and shared configuration behavior."
+++

## Updating

OmAgents for OpenCode follows OpenCode's plugin update rules.

- The installer records the plugin by its bare package name (`@omagents/omagents`). A bare name stays on the version OpenCode installed; it never updates itself, and rerunning `npx @omagents/omagents` only refreshes configuration (including the `websearch` default), not the installed plugin.
- Check and install updates manually at any time:

  ```bash
  opencode plugin check                      # report available updates
  opencode plugin update @omagents/omagents  # install the latest published version
  ```

- To update automatically — checked at startup and every 24 hours, reloaded in place, with the previous version kept running if a new one fails to load — follow a version in `opencode.json`:

  ```json
  { "plugins": ["@omagents/omagents@latest"] }
  ```

  A version range such as `@omagents/omagents@^0.27` follows matching versions only. Restart OpenCode after editing the entry.

- Codex, DSH, and Pi are updated by rerunning their installers: `npx @omagents/omagents-codex` refreshes the copied Search Proxy and the provider/credential snapshot, `dsh plugin --profile web add @omagents/omagents-dsh` refreshes the DSH bundle row, and `npx @omagents/omagents-pi` refreshes the Pi package entry in `~/.pi/agent/settings.json`.

## Prompt Cache Compatibility

Caching is handled by the host's AI layer and the model route; OmAgents only controls where its own per-turn content sits. This table records that placement, not measured savings.

| Host         | Token cache optimization | Per-turn OmAgents content                     | Placement                                                            |
| :----------- | :----------------------- | :-------------------------------------------- | :------------------------------------------------------------------- |
| **OpenCode** | ✅                       | Job Board text part                           | Front of the last user message; earlier history stays byte-identical |
| **DSH**      | ✅                       | Runtime-context snapshot (fixed note + Board) | Its own final user message, committed only when the content changes  |
| **Pi**       | ✅                       | Job Board note                                | Final user turn, or appended after a tool result                     |
| **Codex**    | —                        | None                                          | Static skills and MCP configuration generated at install time        |

✅ means OmAgents' per-turn content does not invalidate an already cached history prefix. It is not a promise of a cache-hit rate, token saving, or cost reduction on any route.

## On-demand Loading

OpenCode, DSH, and Pi keep large catalogs out of the resident prompt while retaining compact guided routing and current Board/state guidance. Codex instead receives static skills and MCP configuration at install time; it has no per-request OmAgents routing contract or Job Board.

- **Skills:** every host receives the same 31 skills. DSH registers native skill providers and Pi registers its native lazy catalog through `resources_discover`; both advertise each skill's name, description, and absolute path first and load the rendered `SKILL.md` body only when the model selects it. The full `using-superpowers` workflow is never resident. Pi also omits its materialized copy of any skill already provided by a higher-priority user-level skill directory, or by a project directory in a trusted project, so Pi keeps that skill without a collision warning.
- **MCP tools:** built-in servers register through each host's native MCP support. DSH marks large catalogs (`agentmemory`, `github`) as `on-demand`, so their schemas stay out of every agent tool list until `mcp__<server>__load_tools` is called; small research-critical servers stay eager. Pi exposes the same catalog as `mcp__<server>__<tool>` and declares server-level `exposure` (`deferred` for the two large catalogs, `direct` otherwise).
- **Python:** only `jinja2` is automatic, but provisioning follows the host. OpenCode starts the persistent base nonblocking during plugin setup on V2 and provisions it during `session.created` on V1; DSH waits until a selected skill body references the base interpreter; Pi starts it on `session_start` without blocking the first session. Codex uses its generated SessionStart provisioning hook. Project overlays are created only when a project asks for them.
- **Routing contract:** OpenCode, DSH, and Pi inject a compact Superpowers and OmAgents contract per provider request. It offers guided routing without embedding full skill bodies or imposing a mandatory workflow; direct use of native tools remains the default. For Pi coexistence with upstream Superpowers, OmAgents carries the stable upstream marker so upstream yields, and removes a legacy full bootstrap if upstream ran first. The result is one compact contract, not simple marker-based skipping.
- **Parallel delegation:** Core policy sizes useful, ready independent problem domains instead of files, avoids redundant scouting, batches same-shape edits, and requires complete owner briefs and risk-based verification. Pi children inherit the caller's model and thinking level; follow-up uses a new attempt in the same persisted lane, resuming when idle or queueing while active, and joins happen at dependency or synthesis barriers.
- **Pi Job Board:** `subagent` starts a real `pi` child process and returns a Job Board ID immediately. Terminal outcomes are injected once as `injected`; Pi has no acknowledgement boundary, so OmAgents never claims `acknowledged`.
