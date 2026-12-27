+++
title = "Skills 与路由"
description = "共享的 31 个 skills 目录、语言中立描述、宿主专用渲染与紧凑引导路由。"
+++

## 语言中立的技能路由

全部 31 个技能在五种宿主上共享语言中立的能力边界；不会创建 locale 后缀的技能文档或语言专用目录变体。Core 在发现和渲染前应用同一份有效描述覆盖，同时保留上游 Superpowers 正文和资源；贡献者绝不编辑 `node_modules/superpowers`。每条有效描述都必须符合既定的 `Use`/`Trigger` 语法，并且最多为 320 个 JavaScript UTF-16 code units。

[路由与证据指南](https://github.com/omagents/omagents/blob/main/docs/skill-routing.md) 区分结构性 Office 编辑（`officecli`）与显式 Python 工作流或不受支持的求值（`agents-python-tools`），区分只读审计与重构、删除和清理，区分需求探索、计划与执行，区分请求审查与处理已收到的反馈，区分发布门禁与完成检查，以及代码调试与 Superpowers 会话诊断。

静态语料库验证只检查声明，不是模型行为证据。实时观察必须记录 fresh session、实际技能加载事件以及活动路径和哈希。原始事件未被复现，因此不声称路由得到因果改进。Pi 的 shadow warning 仅表示 Core 副本未激活，并不表示获胜的用户副本缺失或过期，也绝不授权修改用户技能。

## Skills 与 MCP Servers

16 个 OmAgents skills 为：

`deep-research`、`privilege-escalation`、`agents-python-tools`、`markitdown-converter`、`officecli`、`playwright-web-scraping`、`init-deep`、`remove-ai-slops`、`remove-deadcode`、`github-triage`、`tech-debt-audit`、`ast-grep`、`work-with-pr`、`pre-publish-review`、`hyperplan` 和 `refactor`。

诊断使用确定性的独立 doctor/health CLI：OpenCode 用 `omagents-doctor`，Codex 用 `omagents-codex-doctor`，DSH 用 `omagents-dsh-doctor`，Pi 用 `omagents-pi-doctor`。它们默认只读且离线，`--json` 输出结构化健康信息，DSH 还支持通过 `--runtime-health <path>` 读取导出的原生健康记录。每份报告的 `health` 映射统一使用 `ready`/`degraded`/`unknown`，诊断只包含有界的 `code`/`reason`/`remediation`；未证实的能力保持 `unknown`，health/doctor 文本会移除物理路径、URI 和凭据值。Pi 通过 `parallel_status` 暴露同一映射，DSH 也在 `parallel_status` 和 `/ps` 中提供；无需模型可调用的诊断 skill。原生后台执行、`/ps`、`parallel_status`、`cancel_task`、共享的 `lsp` 工具，以及通过 MCP 提供的 codegraph 仍可直接使用，无需专门的路由 skill。

Superpowers 另外提供 15 个流程 skills。Core 为 `opencode-v1`、`opencode-v2`、`codex`、`dsh` 和 `pi` 渲染共享 skills；控制流程不同时使用完整的宿主专用覆盖版本。对于 Superpowers skills，所有以 `docs/superpowers` 为根目录的文档路径都会渲染为以 `docs` 为根目录，并保留后续目录（例如 `docs/specs/` 和 `docs/plans/`）。每个渲染后的 Superpowers skill 还附带一条文档路径注记：项目中扁平化之前的遗留目录树是只读历史，新文档一律写入扁平化后的 `docs/` 路径。现有文档永远不会被自动迁移、移动或删除。OpenCode V2、DSH 和 Pi 使用原生 `subagent` 语义，均不带 `background` 参数。

<!-- prettier-ignore -->
| MCP                   | 类型                                 | 行为                                                                                                      |
| :-------------------- | :----------------------------------- | :-------------------------------------------------------------------------------------------------------- |
| `agentmemory`         | 本地                                 | Session 记忆和审计                                                                                        |
| `codegraph`           | 本地                                 | 代码库符号图和探索                                                                                        |
| `context7`            | 本地                                 | 通过 `@upstash/context7-mcp` 搜索文档                                                                     |
| `websearch`           | `auto` 时为本地；显式 `exa` 时为远程 | 自动使用 `Exa → Keenable → You.com` Proxy，或匿名/通过 `EXA_API_KEY` 鉴权直连托管 Exa MCP                 |
| `keenable` | 远程                                 | 选择 `keenable` provider 时使用带密钥的私有 MCP 或免密钥公共端点                                          |
| `youdotcom`           | 远程                                 | 选择 `youcom` provider 时使用带密钥的 `https://api.you.com/mcp` 或免密钥的 `https://api.you.com/mcp/free` |
| `github` / `grep_app` | 远程                                 | 有 token 时使用 GitHub Copilot MCP；否则通过 `mcp.grep.app` 搜索公开代码                                  |

用户定义的 MCP 配置优先于内置注册。
