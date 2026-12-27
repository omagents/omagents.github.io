+++
title = "代码智能与 LSP"
description = "一个共享 LSP 引擎，提供诊断、导航、hover、符号、先预览后应用的编辑，以及仅限 Linux 的安全变更。"
+++

## 代码智能与 LSP

一个共享 Core LSP 引擎支撑所有宿主：OpenCode、DSH 和 Pi 使用原生 `lsp` 工具，Codex 使用 `mcp__lsp__lsp`。它提供 `diagnostics`、`definition`、`type_definition`、`implementation`、`references`、`hover`、`symbols`、`status`、`capabilities` 和 `reload`，以及先预览后应用的编辑动作 `format`、`rename`、`rename_file`、`code_actions` 和持久化的 `recovery` 检查。请求绝不携带主体、根目录或授权：权限来自宿主会话。

服务器来自 `~/.omagents/lsp.json`（用户）或 `<project>/.omagents/lsp.json`（仅受信任项目，且需要经批准的命令）。会自动检测已验证的 TypeScript 6.0.x 与 7.1.x 布局。语言服务器始终由用户安装，绝不会自动下载；工作区未解析到服务器时既不会注册工具也不会启动进程。读取在工作区内获得授权并在结算时重新计算哈希，因此过期的答案会被报告，而不是凭空生成。

每个写入动作都会返回带 apply token 的预览。实际应用还要求宿主签发绑定到该精确预览的授权，以及宿主证实的 secure mutation 能力；缺少其中任一项时，apply、rollback 和 recovery 都会返回 `unsupported` 且不会触碰工作区，也不存在基于路径的回退方案。

无论服务器在哪里解析成功，`status` 与 `capabilities` 都可以工作。必须读取或重新哈希工作区文档的动作——导航、hover、符号、诊断验证、reload 同步以及所有编辑预览或应用——需要描述符相对的安全读取，JavaScript 引擎仅在 Linux（`/proc/self/fd`）提供这种能力；在 macOS 和 Windows 上这些动作返回 `unsupported`，而不会退回到路径名检查。应用编辑还需要仅限 Linux 的安全变更原语以及带外授权。Codex 通过复制到 plugin cache 的 stdio MCP server 访问同一引擎，并且只有在宿主明确证明一个 stdio 连接只服务一个会话、并提供会话角色与规范工作区根目录时才暴露工具。默认安装器不提供这种证据，因此 Codex 在宿主提供之前保持 fail-closed。
