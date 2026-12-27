+++
title = "宿主与支持矩阵"
description = "对比 OpenCode、Codex、DeepSeek Harness 与 Pi 的集成界面、已安装能力与恢复行为。"
+++

## 支持矩阵

| 宿主或角色                       | 软件包                     | 安装                                                  | Skills                                     | 后台执行与恢复                                                                                                         | 管理界面                                                                  |
| :------------------------------- | :------------------------- | :---------------------------------------------------- | :----------------------------------------- | :--------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------ |
| **OpenCode 1.x 和 OpenCode 2.x** | `@omagents/omagents`       | `npx @omagents/omagents`                              | **31**：16 个 OmAgents + 15 个 Superpowers | V1 使用 `task(background: true)`；V2 使用原生 `subagent(...)`，始终在后台运行。进程内 Core Job Board、结果投递和恢复。 | `/ps`、`parallel_status`、`cancel_task`、父上下文结果和 OpenCode TUI 状态 |
| **Codex**                        | `@omagents/omagents-codex` | `npx @omagents/omagents-codex`                        | **31**：16 个 OmAgents + 15 个 Superpowers | Codex 原生 subagents。不安装 OpenCode 并行引擎或 DSH Web Job Board。                                                   | Codex 原生界面和 skills                                                   |
| **DeepSeek Harness (DSH)**       | `@omagents/omagents-dsh`   | `dsh plugin --profile web add @omagents/omagents-dsh` | **31**：16 个 OmAgents + 15 个 Superpowers | 原生异步 `subagent` 生命周期、进程内 Board、取消、恢复、`/ps`、`parallel_status` 和 `cancel_task`           | 经授权的 Remote `watchJobs` 流和原生 React Web Job Board                  |
| **Pi**                           | `@omagents/omagents-pi`    | `npx @omagents/omagents-pi`                           | **31**：16 个 OmAgents + 15 个 Superpowers | 通过 Session 级 Core Job Board 运行真实的后台 `pi` 子会话，持久化到 `sessions/<parentSessionId>/board.jsonl`，支持取消和重启恢复                      | `/ps`、`parallel_status`、`cancel_task` 和父上下文结果                    |
| **共享库，不是宿主 plugin**      | `@omagents/core`           | 作为依赖自动安装，无需用户单独安装                    | 共享 skill 定义和 Superpowers 资源         | 宿主无关的执行状态、持久化、MCP 解析、研究资源和 Python 环境                                                           | 无独立 UI                                                                 |

所有宿主软件包只依赖相同版本的 Core，互不依赖。

**OpenCode 1.x 已冻结。** 上游已停止发布（最后版本 `v1.19.6`，2026-11-17），其安装程序现在会提示升级到无法加载 V1 插件代码的 OpenCode 2。OmAgents 只保留双入口以让 1.x 用户继续可用，不再新增任何 V1 专属功能，并在 **2027-05-01** 当天或之后的首个版本中移除该支持。
