+++
title = "后台任务与 Job Board"
description = "OpenCode、DSH 与 Pi 如何观测原生后台 subagents、受限结果、取消、transcript 与恢复。"
+++

## Board 所有权与受限结果

Board 所有权按进程或 parent Session 隔离，不再按 profile 共享。OpenCode V2 和 DSH 使用进程内内存 Core `JobBoard`；旧存储损坏不会阻止原生 `subagent`/`subagent_fork`，DSH Remote 和 React wire 行为保持不变。Pi 将每个 parent Session 的事件写入 `<config-dir>/omagents/sessions/<parentSessionId>/board.jsonl`，子会话和 transcripts 位于同一 Session 目录。第二个活 Pi 进程打开同一 Session 时只能只读观察；死锁或不可读锁会自动接管，不可写配置目录则使用没有持久 continuation 的内存 Board。启动核对是 Session 内的 Fail-Open：没有活 PID 的任务变为 `interrupted`，终态不会重新变成 running，queued prompt 不会重放。不存在 Board Service、profile tenure、`recovery_required` 修复流程或旧文件在线迁移；Research 仍保留 run 级 sealed plan 和授权边界。

结果可通过不透明 ID 引用 artifacts，在 OpenCode、DSH 和 Pi 上经由 `read_artifact` 读取：偏移量按字节计算，单次调用最多返回 64 KiB，每次调用都会重新校验 job scope，缺失与超出范围的 ID 返回相同的 not-found。类型化结果通过内容哈希标识，因此即使摘要相同，新的负载也会再次投递，旧式摘要绝不会覆盖类型化结果。终态并不证明整个进程树已被回收：Pi 只记录直接 leader 的退出证据，并将后代状态保持为 `unknown`。

## OpenCode V2 Job Board 投递

OpenCode V2 会让 `pending` 和此前 `injected` 的结果在启发式空闲确认之前继续可在主上下文中投递，因此未确认的结果可能跨多个主上下文重复出现。真正迟到的结果/错误补全会重新打开通知，即使此前已经确认。投递是尽力而为的：崩溃或其他投递结果不确定的情况可能产生重复通知；确认不证明模型已理解内容，也不保证 exactly-once（恰好一次）投递。`parallel_status` 是所有保留记录的权威完整读取接口；提示词预览不能替代它。

## DSH Job Board 行为

DSH 软件包安装完整的 Host 和 Web Client，而不是仅有 skills 的 plugin。Web Job Board 使用带 revision 的 Remote 全量集合帧，在重连后以新的 baseline 开始，并且不会轮询运行中的任务。它提供全部/运行中/需注意/已完成筛选、结果和错误详情、通知状态、取消确认、stale/permission/degraded 视图以及 DSH 主题集成。

取消请求被接受并不代表已确认终止。本地中断会停止子 agent 的**当前轮次**，其**后代会继续运行**，除非分别取消。**External one-shot** 运行会永久停止，且**无法恢复**。在 UI 中查看详情绝不会确认模型通知。

重启后，DSH 从空的进程内 Board 开始，只跟踪新的 runtime；在 runtime 内，它会根据宿主权威状态核对活动任务。只有在**没有可权威观测到的活动运行**时，缺失或不可读的结果才会变为 `interrupted`，绝不会伪造成功。已观测到的 **active external** 运行遇到 **cold session-not-found**（冷启动会话缺失）时仍保持活动状态，不会被误判为中断。Remote 访问受活动 DSH profile 和已授权 parent-session scope 限制。有关 UI、取消、恢复、授权、安全和故障排除的详情，请参阅 [DSH 软件包指南](https://github.com/omagents/omagents/blob/main/packages/dsh/README.md)和 [Job Board 指南](https://github.com/omagents/omagents/blob/main/packages/dsh/docs/job-board.md)。

## Pi Job Board 行为

Pi 软件包注册 `subagent`、`subagent_fork`、`send_message`、`subagent_log`、`wait_for_jobs`、`parallel_status`、`cancel_task`、`/ps`、`/agents` 和 `/send`。每个 `subagent` 都以 `OMAGENTS_PI_ROLE=subagent` 启动独立 `pi` 子进程并立即返回，因此一条 assistant 消息可以启动多个 lane。持久 lane 由独立 attempt 组成，`send_message` 恢复空闲 lane 或排队下一次 attempt，`subagent_fork` 只继承父会话已完成的回合，不支持回合中 steering。记录持久化在 `<config-dir>/omagents/sessions/<parentSessionId>/board.jsonl`，config 目录为 `PI_CODING_AGENT_DIR` 或 `~/.pi/agent`。`subagent_log` 提供有界授权 transcript 切片，失败任务的 Board note 和 `wait_for_jobs` 会附带简短失败追踪，TUI 编辑器上方以非模态方式展示实时活动；`/ps <job-id>` 打开 lane 详情，`/ps history <job-id>` 打开 transcript 浮层，没有 pin 模式。编辑器上方的实时条只回答“现在正在运行什么”：执行超过 300 ms 的父工具调用与后台 lane 共用最多四行，运行中的优先，以对齐的 glyph/名称/耗时列、spinner 和稳定省略号截断显示。进行中的 `wait_for_jobs` 折叠为一行 `N lanes · N running · N done`，并隐藏它覆盖的 lane 行；工具调用一结束，对应行立即消失。完成的 lane 只在有空位时静态显示最后工具和最终 assistant 消息，并在 Board note 投递后或主会话开始新 turn 时清除，而 `/agents` 和 `/ps` 仍保留历史。`wait_for_jobs` 和 `parallel_status` 的工具行以紧凑对齐的表格、`└` 提示和悬挂缩进展开显示，而不是原始折行文本。transcript 是有界派生产物（原始 stdout/stderr artifacts 仍为权威来源），实时活动仅保存在当前进程内存，已完成的受信任研究任务仅在内存中保留 transcript。子会话位于 `omagents/sessions/<parentSessionId>/subagents/`，是明文敏感数据且不自动 GC；恢复时继承原会话 cwd，研究或降级 Board 保持 `pi --mode json -p --no-session` 且不可 continuation，清理可通过 Pi 会话选择器的 **All** 视图完成。

`wait_for_jobs` 阻塞等待当前会话的任务，默认超时 120000 毫秒并返回 `settled`、`timeout`、`aborted` 或 `no-active`；超时不代表子任务失败。Board 变更和 15 秒心跳通过 partial results 更新工具行，且绝不进入对话历史；结果正文仍通过 Board note 抵达。中止等待绝不会取消子任务。可将其用于显式 join，或结束 TUI turn 让 wake-on-idle 恢复工作流。原生 `agent_start`/`agent_settled` 跟踪仅向存在待处理结果的空闲 TUI 父会话发送一次去重的轻量 `omagents-board-wakeup`，其中仅包含别名与状态，绝不含结果正文。忙碌或正在等待的父会话使用常规 Board note，而非 TUI 会话和启动核对绝不会自动唤醒。始终禁止使用 `sleep` 轮询。

实际子进程结果决定完成，仅无输出绝不会将任务标记为完成。子进程在显式 `OMAGENTS_PI_TASK_TIMEOUT_MS` 期限内无输出（默认一小时；有输出即重新计时；非正数表示禁用）时，会以 `CHILD_TIMEOUT` 记录为 `failed`：先发送 `SIGTERM`，五秒后升级为 `SIGKILL`。取消同样先发送 `SIGTERM`，五秒后升级为 `SIGKILL`，并在子进程退出前保持 `cancelling`；受理取消不等于 `cancelled`。每个 parent Session 使用 live-PID `session.lock`：第二个活 Pi 进程打开同一 Session 时只读且不能变更或续跑 lane，死锁或不可读锁会自动接管；若配置目录不可用，Pi 使用没有持久 continuation 的临时内存 Board。父进程重启会将未完成任务核对为 `interrupted`，OmAgents 绝不重新附着旧进程或推断成功。Pi 没有 acknowledgement 边界，终态结果只注入一次并保持 `injected`；`parallel_status` 是权威完整读取接口。

## Pi 会话与文件历史

Pi 可通过 `OMAGENTS_PI_FILE_HISTORY=1` 选择启用会话与文件联合切换。受管的 `/tree`、`/fork`、`/clone` 和 `/resume` 会同时恢复会话位置与 Git 工作区状态，`/new` 记录新的基线；不提供仅恢复文件、`/rewind` 或模型工具。快照存放在每个工作区独立的私有裸 Git 仓库 `<config-dir>/omagents/file-history/<workspace-id>/snapshot.git` 中，绑定记录在隐藏的 Pi custom entries 和 fork 谱系中；用户仓库的 HEAD、index、refs、stash 和对象数据库永不被修改。该存储包含明文敏感本地数据，不是备份。切换需要 TUI 确认，并在无界面恢复、分支摘要伴随非空文件恢复、跨工作区 resume、子模块和未绑定旧位置时 fail closed。仅限人工使用的 `omagents-pi-history` CLI 提供默认 dry-run 的可达性 GC（`--apply --yes` 要求确认工作区已停止所有 Pi 进程）、显式 `forget`，以及 recovery 的 inspect/accept/rollback；被保留会话或 fork 引用的快照不会仅因时间久远而被删除。
