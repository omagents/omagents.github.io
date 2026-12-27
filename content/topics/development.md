+++
title = "Development and release"
description = "Repository layout, build and test commands, offline cache and packed-install gates, browser verification, and package release order."
+++

## Development

The [`omagents/omagents`](https://github.com/omagents/omagents) repository is a private npm-workspaces root containing `packages/core`, `packages/opencode`, `packages/codex`, `packages/dsh`, and `packages/pi`. The repository's `.opencode/plugins/index.js` is only a development re-export; product code lives in the packages. Deep-research templates remain under `packages/core/skills/deep-research/templates/`.

```bash
# All root and workspace tests
npm test

# Offline lifecycle evaluation (core, LSP navigation/recovery, or all)
npm run test:eval -- --suite all

# Build and test DSH
npm run build --workspace @omagents/omagents-dsh && npm test --workspace @omagents/omagents-dsh

# Verify the offline cache seal, then packed artifacts and the browser flow
npm run cache:seal:offline
npm run pack:all
npm run test:packed
npm run test:browser
```

Only the explicit preparation commands `npm run cache:seed` and `npm run browser:install` may use the network. `npm run test:packed` requires an existing offline seal and fails fast when a dependency or fingerprint is missing, and `npm run test:browser` accepts only `OMAGENTS_PLAYWRIGHT_EXECUTABLE` or the pinned pre-provisioned Chromium.

Every release must use one aligned version and **build, test, pack, and publish all five packages together**, in this deterministic order:

`@omagents/core → @omagents/omagents → @omagents/omagents-codex → @omagents/omagents-dsh → @omagents/omagents-pi`

Core is published first because every host depends on it. The hosts are sequential only for deterministic logs and failure handling; there are no host-to-host dependencies. See [CONTRIBUTING.md](https://github.com/omagents/omagents/blob/main/CONTRIBUTING.md) for verification requirements and the current platform/browser confirmation scope.

## Uninstallation

Use the selected host's plugin management to remove or disable its OmAgents package. For DSH, disabling the bare `@omagents/omagents-dsh` Loader row disables both the Host and its Web Client. For Pi, use `pi remove @omagents/omagents-pi` or delete the entry from `~/.pi/agent/settings.json`. Core remains only as a dependency of an installed host. Python environments are not automatically deleted.

## License

MIT — see [LICENSE](https://github.com/omagents/omagents/blob/main/LICENSE).
