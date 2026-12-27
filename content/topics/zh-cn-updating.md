+++
title = "更新与配置"
description = "了解宿主更新规则、Prompt Cache 放置方式、按需加载与共享配置行为。"
+++

## 更新

OmAgents 的 OpenCode 插件遵循 OpenCode 的插件更新规则。

- 安装器以裸包名（`@omagents/omagents`）记录插件。裸包名会停留在 OpenCode 已安装的版本上，永远不会自动更新；重新运行 `npx @omagents/omagents` 只会刷新配置（包括 `websearch` 默认值），不会更新已安装的插件本体。
- 随时手动检查并安装更新：

  ```bash
  opencode plugin check                      # 报告可用更新
  opencode plugin update @omagents/omagents  # 安装最新已发布版本
  ```

- 要启用自动更新——启动时和每 24 小时检查一次、原地重载、新版本加载失败时保留旧版本继续运行——请在 `opencode.json` 中跟随一个版本：

  ```json
  { "plugins": ["@omagents/omagents@latest"] }
  ```

  版本范围（如 `@omagents/omagents@^0.17`）只在范围内移动。编辑该条目后请重启 OpenCode。

- Codex、DSH 和 Pi 通过重新运行各自的安装器更新：`npx @omagents/omagents-codex` 会刷新复制的 Search Proxy 和 provider/凭据快照，`dsh plugin --profile web add @omagents/omagents-dsh` 会刷新 DSH bundle 行，`npx @omagents/omagents-pi` 会刷新 `~/.pi/agent/settings.json` 中的 Pi 软件包条目。

## Prompt Cache 兼容性

缓存由宿主的 AI 层和模型路由负责；OmAgents 只决定自身每轮内容的位置。下表记录的是这种放置方式，不代表实测收益。

| 宿主         | Token cache 优化 | 每轮 OmAgents 内容                       | 放置位置                                             |
| :----------- | :--------------- | :--------------------------------------- | :--------------------------------------------------- |
| **OpenCode** | ✅               | Job Board 文本 part                      | 最后一条 user 消息的最前面；更早的历史保持逐字节一致 |
| **DSH**      | ✅               | Runtime-context 快照（固定说明 + Board） | 独立的尾部 user 消息，仅在内容变化时提交             |
| **Pi**       | ✅               | Job Board note                           | 最后一条 user 消息内，或工具结果之后追加             |
| **Codex**    | —                | 无                                       | 安装期生成的静态 skills 和 MCP 配置                  |

✅ 表示 OmAgents 的每轮内容不会让已缓存的历史前缀失效；这不代表任何路由上的缓存命中率、token 节省或成本下降承诺。

## 按需加载

OpenCode、DSH 和 Pi 在保留紧凑引导路由以及当前 Board/状态指引的同时，不会把庞大目录常驻在提示词中。Codex 则使用安装时生成的静态 skills 和 MCP 配置，没有每次请求注入的 OmAgents 路由契约或 Job Board。

- **Skills：**所有宿主都获得相同的 31 个 skills。DSH 注册原生 skill provider，Pi 通过 `resources_discover` 注册原生惰性目录；两者都先提供每个 skill 的名称、描述和绝对路径，仅在模型选择时才加载渲染后的 `SKILL.md` 正文。完整的 `using-superpowers` 工作流从不常驻。如果更高优先级的用户级技能目录已经提供同名 skill，或受信任项目中的项目级目录提供了同名 skill，Pi 就不再物化 OmAgents 的副本，因此 Pi 会保留该 skill 且不会输出冲突警告。
- **MCP 工具：**内置 server 通过各宿主原生 MCP 支持注册。DSH 将大型目录（`agentmemory`、`github`）标记为 `on-demand`，在调用 `mcp__<server>__load_tools` 之前，其 schema 不会出现在任何 agent 的工具列表中；小型且研究关键的 server 保持 eager。Pi 以 `mcp__<server>__<tool>` 暴露同一目录，并声明 server 级 `exposure`（两个大型目录为 `deferred`，其余为 `direct`）。
- **Python：**只有 `jinja2` 是自动安装的，但配置时机随宿主而异。OpenCode V2 在 plugin setup 时以非阻塞方式启动持久 base 配置，V1 则在 `session.created` 时进行配置；DSH 会等到选中的 skill 正文引用 base 解释器；Pi 在 `session_start` 启动配置，不阻塞首次会话。Codex 使用生成的 SessionStart 配置钩子。项目 overlay 仅在项目需要时创建。
- **路由契约：**OpenCode、DSH 和 Pi 在每次 provider 请求时注入紧凑的 Superpowers 与 OmAgents 契约。它提供选择工具和 skill 的引导，不嵌入完整 skill 正文，也不强制工作流；直接使用原生工具仍是默认方式。在 Pi 与上游 Superpowers 共存时，OmAgents 会携带稳定的上游标记使上游让路；若上游先运行，则先移除旧的完整 bootstrap，再插入紧凑契约。这样统一并替换重复引导，而不是仅仅根据标记跳过 OmAgents。
- **并行委派：**Core 策略按真正有用且已就绪的独立问题域分配任务，而不是机械地按文件拆分；避免重复侦察，合批同形小编辑，并要求完整的 owner brief 和基于风险的验证。Pi 子任务继承调用方的模型与思考级别；后续工作通过同一 lane 的持久会话在新 attempt 中继续；空闲时恢复，活跃时排队，并在依赖或汇总屏障处 join。
- **Pi Job Board：**`subagent` 启动真实的 `pi` 子进程并立即返回 Job Board ID。终态结果只注入一次并标记为 `injected`；Pi 没有确认边界，因此 OmAgents 绝不会声称 `acknowledged`。
