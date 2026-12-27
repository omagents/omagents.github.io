+++
title = "Code intelligence and LSP"
description = "One shared LSP engine with diagnostics, navigation, hover, symbols, preview-first edits, and Linux-only secure mutation."
+++

## Code Intelligence (LSP)

One shared Core LSP engine backs every host: the native `lsp` tool on OpenCode, DSH, and Pi, and `mcp__lsp__lsp` on Codex. It provides `diagnostics`, `definition`, `type_definition`, `implementation`, `references`, `hover`, `symbols`, `status`, `capabilities`, and `reload`, plus the preview-first edit actions `format`, `rename`, `rename_file`, `code_actions`, and the durable `recovery` inspection. Requests never carry a principal, root, or grant: authority comes from the host session.

Servers come from `~/.omagents/lsp.json` (user) or `<project>/.omagents/lsp.json` (trusted project only, with an approved command). Verified TypeScript 6.0.x and 7.1.x layouts are detected automatically. The language server itself is always user-installed, never downloaded, and a workspace that resolves no server gets no tool and no process. Reads are authorized inside the workspace and re-hashed at settlement, so a stale answer is reported instead of invented.

Every write action returns a preview with an apply token. Applying additionally requires a host-issued grant bound to that exact preview and a host-proven secure mutation capability; without both, apply, rollback, and recovery return `unsupported` without touching the workspace, and there is no path-based fallback.

Registration, `status`, and `capabilities` can be available wherever a server resolves. Actions that must read or re-hash workspace documents — navigation, hover, symbols, diagnostics verification, reload synchronization, and every edit preview or apply — require descriptor-relative secure reads, which the JavaScript engine provides only on Linux (`/proc/self/fd`); on macOS and Windows those actions return `unsupported` rather than falling back to a pathname check. Applying edits additionally requires the Linux-only secure mutation primitive and an out-of-band grant. Codex reaches the same engine through a stdio MCP server copied into its plugin cache, and exposes the tool only when the host explicitly attests that one stdio connection serves exactly one session with a session role and a canonical workspace root. The default installer supplies no such evidence, so Codex stays fail-closed until the host provides it.
