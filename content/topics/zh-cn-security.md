+++
title = "安全与信任边界"
description = "报告策略、宿主信任边界、受限授权、fail-closed 受信任读取，以及平台、子进程环境与凭据规则。"
+++

## 受支持版本与漏洞报告

受支持的发布版本线与披露流程维护在 [SECURITY.md](https://github.com/omagents/omagents/blob/main/SECURITY.md) 中。请不要为安全漏洞创建公开 GitHub issue，而应通过 GitHub Security Advisories 或 [security@omagents.dev](mailto:security@omagents.dev) 私下报告，并附上描述、复现步骤、受影响版本、影响与建议修复方式。

## 信任边界与授权

OmAgents 扩展宿主原生工具，并把权限锚定在宿主会话中。Board 状态按宿主进程或 parent Session 隔离，而不是使用 profile 级写入者。每次 `read_artifact` 都重新检查 job scope，从字节偏移读取最多 64 KiB，并让缺失与超出范围的 ID 返回相同的 not-found。类型化结果带内容哈希，旧式结果摘要绝不会覆盖类型化结果字段。

用户定义的 MCP 配置以及更高优先级的用户或受信任项目 skills 优先于内置注册。项目 LSP 配置与命令要求已证实的项目信任和经批准的命令。写入动作只有在宿主签发绑定到精确预览的 grant，且宿主证实 secure mutation 能力时才能应用；默认 Pi 与 DSH 宿主不提供该能力，因此编辑保持仅预览。Codex LSP 在宿主证明每个 stdio 连接只服务一个会话之前保持 fail-closed。

## 平台与凭据规则

需要通过描述符相对父目录读取来固定证据的受信任 [Deep Research](/topics/zh-cn-deep-research/) 读取，以及 [LSP](/topics/zh-cn-lsp/) 安全文档读取与变更，仅在 Linux（`/proc/self/fd`）可用。在 macOS 和 Windows 上这些操作返回 `unsupported`，不会退回到路径名检查。子进程环境基于允许列表构建，并拒绝 loader 与解释器注入变量。Codex 在安装时固化 provider 与凭据配置，并在平台支持时以私有 POSIX 权限（目录 `0700`、文件 `0600`）保存含密钥的 plugin 文件。

请私下报告安全问题并遵循负责任披露流程。绝不要为了通过测试或审计发现而削弱 fail-closed 约束。
