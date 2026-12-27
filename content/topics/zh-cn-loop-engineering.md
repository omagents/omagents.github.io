+++
title = "循环工程（Loop Engineering）"
description = "共享 Loop Engineering 基础设施：为大型任务活动提供持久队列、预算、重试、结构化失败、证据绑定完成与 fail-closed 验证。"
+++

循环工程（Loop Engineering）是共享基础设施，不是 31 个目录 skills 之一。位于 `packages/core/skills/_shared/scripts/loop_engine.py` 的共享引擎为 [Deep Research](/topics/zh-cn-deep-research/) 和可选的大型任务活动计划提供持久队列、重试、预算与验证；小型或有界任务保持直接执行。

## 队列与任务活动

小型、边界清晰的任务保持直接执行。Deep Research 使用 run 级队列；代码维护变更模式只有在经过验证的计划为真正的大型 campaign 设置 `plan.campaign.required` 时，才创建持久批次。队列状态保存在 `.omagents/loops/<skill>/tasks.json`，上下文清除后仍可恢复。`init` 只创建新队列并拒绝覆盖已有队列；`ensure --plan` 将恢复绑定到精确的计划字节，不重置已有结果。`maxAttempts` 耗尽后会阻止选择新任务，必须经过用户审查并提高额度；`maxTasks` 只限制后续追加的行，两种限制都会保留已完成证据。`next` 只读取而不认领任务，因此可信变更批次必须按项目根目录串行执行。

结构化失败区分 `transient`、`permanent`、`interrupted` 和 `cancelled`；只有带有新假设或新证据的 transient 失败才会重新排队，重复的失败 key 会提前阻止无进展重试。旧式字符串失败仍在累计三次失败后 blocked。`complete --evidence` 要求精确的计划身份、匹配的结果字节以及同操作验证证据。`status --json` 区分 `noPending`、`allRowsCompleted` 和 `allRowsVerified`：空队列、存在 blocked 行或 `next = null` 都不代表成功；成功的证据 campaign 必须满足 `allRowsVerified: true`。共享代码维护工具验证带类型的 findings，以精确 argv 执行项目声明的检查，保留日志和哈希，并在失败时关闭通过路径；只有 lint 证据不能证明行为保持不变。

共享引擎支撑 Deep Research 的 run 级队列，以及 `refactor`、`remove-ai-slops` 和 `remove-deadcode` 的可选大型任务活动队列。`tech-debt-audit` 保持只读，`github-triage` 可持久化单独批准的变更清单，`hyperplan`、`pre-publish-review` 和 `init-deep` 不创建重试队列。
