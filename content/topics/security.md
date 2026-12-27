+++
title = "Security and trust boundaries"
description = "Reporting policy, host trust boundaries, scoped authorization, fail-closed trusted reads, and platform, child-environment, and credential rules."
+++

## Supported versions and reporting

Supported release lines and the disclosure process are maintained in [SECURITY.md](https://github.com/omagents/omagents/blob/main/SECURITY.md). Do not open a public GitHub issue for a vulnerability. Report it privately through GitHub Security Advisories or [security@omagents.dev](mailto:security@omagents.dev) with a description, reproduction steps, affected versions, impact, and any suggested fix.

## Trust boundaries and authorization

OmAgents extends host-native tools and keeps authority anchored in the host session. Board state is scoped to the host process or parent Session rather than a profile-wide writer. Every `read_artifact` call re-checks job scope, returns at most 64 KiB from byte offsets, and maps missing and out-of-scope IDs to the same not-found. Typed results are content-hashed, and a legacy result summary never overwrites typed result fields.

User-defined MCP configuration and higher-priority user or trusted-project skills take precedence over built-in registrations. Project LSP configuration and commands require proven project trust and an approved command. A write action applies only with a host-issued grant bound to the exact preview and a host-proven secure mutation capability; stock Pi and DSH hosts do not supply that capability, so edits remain preview-only. Codex LSP stays fail-closed until the host attests one stdio connection per session.

## Platform and credential rules

Trusted [Deep Research](/topics/deep-research/) reads that pin evidence through descriptor-relative ancestor reads and [LSP](/topics/lsp/) secure document reads or mutation are Linux-only (`/proc/self/fd`). On macOS and Windows those operations return `unsupported` instead of falling back to pathname checks. Child environments are built from an allowlist that rejects loader and interpreter injection variables. Codex snapshots provider and credential configuration at install time and stores secret-bearing plugin files with private POSIX modes (`0700` directories, `0600` files) where the platform supports them.

Report security issues privately and follow responsible disclosure. Never weaken a fail-closed contract to clear a test or audit finding.
