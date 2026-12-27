+++
title = "Installation"
description = "Choose the package for OpenCode, Codex, DeepSeek Harness, or Pi, install it with the host installer, and verify runtime requirements."
+++

## Host installers

Choose the package for your host. The installer takes no host positional argument.

```bash
# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi
```

Restart the host after installation. `@omagents/core` is installed automatically as a dependency; **do not install it separately as a plugin**. The current release candidate aligns all five packages at **0.27.0**.

## Runtime requirements

Python 3.11+ must be available on PATH for Python-backed skills (see [Python environments](/topics/python-environments/)). DSH requires Node.js `^24.22.3 || >=26.13.1` and DSH `>=0.3.0-rc.4 <0.3.1-0`. Pi requires Pi `>=1.10.0 <2`. There is no per-profile Board Service or separate Board runtime: OpenCode and DSH use process-local Boards, while Pi stores each parent Session's events in its own host process.

Compare integration surfaces in [Hosts and support matrix](/topics/hosts/) and review host-specific upgrade rules in [Updating and configuration](/topics/updating/).
