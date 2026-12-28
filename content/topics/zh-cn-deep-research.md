+++
title = "Deep Research"
description = "自适应研究模式、lease 安全派发、证据审计、受信任研究工具与 Jinja2 报告。"
+++

## 工作区与工件

Deep Research 的 `--workspace <dir>` 只用于公开交付物。计划、原始发现、检查点、派生产物、provenance 和 run 级 [循环工程](/topics/zh-cn-loop-engineering/) 队列保存在 `.omagents/deep-research/<run-id>/`。如果 workspace 会包含这些内部状态，新运行会被拒绝；旧布局 workspace 仍可读取和恢复，不会自动迁移。Jinja2 模板位于 `packages/core/skills/deep-research/templates/`，不存在根级 `templates/` 目录。

## 自适应研究模式与证据

`--mode auto` 对明确的 `quick`/`brief`/`simple`/`fact[-\s]?check` 请求选择 `quick`，对明确的 `deep dive`/`exhaustive`/`comprehensive`/`multi[-\s]round`/`full research` 请求选择 `deep`，其余情况选择 `standard`；显式指定的模式始终优先。所有模式都有经过验证的硬性预算：

| 预算                             | `quick` | `standard` |  `deep` |
| :------------------------------- | ------: | ---------: | ------: |
| Items / 初始任务数               |   1 / 1 |      6 / 6 | 24 / 24 |
| 每个任务的来源数                 |       2 |          4 |       8 |
| 并发 children 数                 |       1 |          3 |       6 |
| 每个任务的 search / fetch 调用数 |   3 / 2 |      8 / 6 | 16 / 12 |
| 每个证据任务的秒数               |     300 |      1,800 |   7,200 |
| 默认缺口轮数                     |       0 |          1 |       3 |

只有查询需要领域发现或时效性时，才运行 landscape discovery 和当前年份搜索指引；quick 绝不会自动启动 discovery。`--discover` 可强制启用 discovery，`--skip-pre-research` 可将其关闭。稳定的历史或架构问题不会自动添加年份过滤条件。

Dispatch lease 保留任务、尝试、dispatch 和原生 job 的身份，因此恢复时会返回现有 lease，而不会重复分派工作。只有实际观测到权威的 `failed`、`interrupted` 或 `cancelled` 结果，才能显式 requeue，并使用新的 dispatch ID 和递增的 attempt；`completed` 与 `no_evidence` 不能当作失败工作重新排队。

任务只有在获得有来源支撑的可用证据，或具有包含 attempted queries、原因以及预算内经校验的 search/fetch/elapsed `usage` 的明确 `no_evidence` 结果时才算完成。确定性审计在合成前检查证据，最终验证在合成后检查引用、必需章节、图表块以及 checkpoint/run 身份。语义冲突、来源独立性和额外缺口由父模型判断，而不是由字符串比较判断。
新运行可以用一份经过校验的 plan brief JSON（`query`、`template`、`mode`、`items`、`fields` 及可选配置）通过 `plan --brief` 或 `run-all --brief` 一次性确定计划参数，而不必反复重建 plan JSON。子任务通常只向 `evidence <task-id> --input <payload> --complete` 提交精简证据载荷（`findings`、`gaps`、可选 `outcome`）和实际 usage 参数；CLI 会从计划派生任务身份、校验、写入规范证据，并一步完成 lease。


## 受信任的研究派发

Pi 还将受信任的研究路径暴露为原生工具：`research_create_run` 在当前项目根目录内注册精确的 run 身份，`research_seal_run` 封存规范化 plan 字节，`research_dispatch` 在带 key 的后台子进程上启动一个不可变 action，`research_status` 读取注册与 attempt 状态且绝不启动工作。completion 导出会在受信摄入前重新校验 findings 与证据，然后以确定性工件身份记录类型化结果；重复派发会复用原 attempt，只有权威终态才能开启新 generation。OpenCode 与 DSH 仅把 `research_dispatch` 暴露为显式 `unsupported` 能力，因为它们由模型调用的 subagent 接口无法证明持久化的启动前屏障；上文的常规 deep-research 流程不变。

受信任的注册读取在需要通过描述符相对父目录读取来固定证据与封存 plan 字节时仅限 Linux：JavaScript 读取器要求 Linux `/proc/self/fd`，Python 注册读取在无法固定父目录时（包括 Windows）失败关闭。因此 macOS 和 Windows 上的受信任注册路径返回 `unsupported`；注册/状态仍可报告既有状态，但需要固定读取的 completion 摄入不可用。旧版非注册 deep-research 保留其单 FD 回退，行为不变。
