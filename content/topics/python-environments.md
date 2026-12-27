+++
title = "Python environments"
description = "The persistent OmAgents base environment, on-demand project overlays, interpreter drift repair, and automatic versus on-demand packages."
+++

## Python Environments

Only `jinja2` is automatically provisioned in the persistent agent base. Optional Python tools such as MarkItDown and Playwright are installed **on demand** when their skills need them; they are not part of automatic setup. Project dependencies use an on-demand overlay and never require modifying an existing project `.venv`.

Use the `agents-python-tools` skill for environment selection, cross-platform paths, and CLI instructions. Project commands are implemented by `packages/core/hooks/project-venv.js` in the [`omagents/omagents`](https://github.com/omagents/omagents) repository. Neither the base nor a project environment is automatically deleted.

A base environment is created from the concrete interpreter, not a version-manager wrapper, so a nix/Homebrew upgrade cannot silently repoint an existing environment at a different Python. When that has already happened, the next Python-using request repairs the interpreter link in place from `pyvenv.cfg`; if it cannot, it returns the exact recreate command instead of a bare `No module named pip`. `omagents-pi-doctor` reports the same drift. Pi also keeps startup quiet: a degraded state (in-memory Job Board, a failed skill or MCP server, Python provisioning) appears as an `omagents` footer chip and in `/ps`, never as a line printed above the TUI.
