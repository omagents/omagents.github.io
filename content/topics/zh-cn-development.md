+++
title = "开发与发布"
description = "仓库结构、构建与测试命令、离线 cache 与打包安装门禁、浏览器验证和软件包发布顺序。"
+++

## 开发

[`omagents/omagents`](https://github.com/omagents/omagents) 仓库是私有 npm-workspaces 根，包含 `packages/core`、`packages/opencode`、`packages/codex`、`packages/dsh` 和 `packages/pi`。仓库中的 `.opencode/plugins/index.js` 仅是开发用 re-export；产品代码位于各软件包中。Deep Research 模板保留在 `packages/core/skills/deep-research/templates/`。

```bash
# 所有根测试和 workspace 测试
npm test

# 离线生命周期评估（core、LSP navigation/recovery 或 all）
npm run test:eval -- --suite all

# 构建并测试 DSH
npm run build --workspace @omagents/omagents-dsh && npm test --workspace @omagents/omagents-dsh

# 先校验离线 cache seal，再验证打包产物与浏览器流程
npm run cache:seal:offline
npm run pack:all
npm run test:packed
npm run test:browser
```

只有显式的准备命令 `npm run cache:seed` 和 `npm run browser:install` 可以联网。`npm run test:packed` 需要已存在的离线 seal，缺少依赖或 fingerprint 不符时立即失败；`npm run test:browser` 只接受 `OMAGENTS_PLAYWRIGHT_EXECUTABLE` 或预置的固定版本 Chromium。

每个版本都必须使用统一版本号，并**一起构建、测试、打包和发布全部五个软件包**，顺序固定为：

`@omagents/core → @omagents/omagents → @omagents/omagents-codex → @omagents/omagents-dsh → @omagents/omagents-pi`

Core 首先发布，因为所有宿主都依赖它。四个宿主顺序发布只是为了确定日志和失败处理顺序；它们之间不存在依赖关系。验证要求和当前平台/浏览器确认范围请参阅 [CONTRIBUTING.md](https://github.com/omagents/omagents/blob/main/CONTRIBUTING.md)。

## 卸载

使用所选宿主的 plugin 管理功能移除或禁用对应的 OmAgents 软件包。对于 DSH，禁用指向软件包根目录的 `@omagents/omagents-dsh` Loader 行会同时禁用 Host 和 Web Client。对于 Pi，使用 `pi remove @omagents/omagents-pi` 或从 `~/.pi/agent/settings.json` 中删除该条目。Core 仅作为已安装宿主的依赖保留。Python 环境不会自动删除。

## 许可证

MIT —— 详见 [LICENSE](https://github.com/omagents/omagents/blob/main/LICENSE)。
