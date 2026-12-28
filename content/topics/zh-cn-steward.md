+++
title = "Steward"
description = "面向 GitHub、Gitea 与 GitLab 的自托管多仓库维护 Agent，提供沙箱化 Pi worker、Draft 变更请求与 fail-closed 发布校验。"
+++

## 概览

[Steward](https://github.com/omagents/steward) 是自托管、单机部署的 GitHub / Gitea / GitLab 多仓库维护 Agent。配置 provider URL、类型、token 和明确的仓库允许清单后，Steward 可处理 Issue 实现、Issue 回复 / triage（`steward:reply`）、有上限的平台 CI 修复、Ready for review 转换、可信 PR/MR 评审、安全更新、周期性 janitor 清理，以及经过评审的 retro 提案。

**项目状态：** 已实现 MVP · 未发布。MVP 运行时、CLI 与离线测试已实现；尚未发布，也尚未通过 pilot。生产 draft-pr 写入仍需 real-Podman、对抗性验收与 openstor go/no-go 清单。

## 安全模型

- **平台 CI 保持外部运行。** Steward 不集成也不运行仓库 CI，只推送 `steward/` 分支、创建 Draft 变更请求，并通过平台 API 读取 check/pipeline 结果与可用的失败日志。Gitea 在 MVP 中不提供失败日志，因此相关修复会停止并交由人工处理，而不是猜测。
- **不可信 worker，可信 Publisher。** Pi worker 运行在 `--network=none` 的 Podman 沙箱中，没有 SCM token、daemon secret 或真实模型 key。daemon 侧的 egress proxy 持有上游凭据，并签发短期、按角色限权的代理 token。
- **fail-closed 发布校验。** 每次 push、ready 转换、review、reply 和 label 变更都重新执行授权、head、diff、敏感信息清理以及 quick-action/chat-ops 校验。任何不确定状态都会停止自动化，而不是猜测。
- **仅 Draft，人工合并。** Steward 从不 approve 或 merge。Retro 记忆默认待人工批准；retro 变更仅限于 prompts/docs 提案和待批准记忆。

## 运行模式

Steward 默认使用仅调用 API 的 `observe` 模式，不执行任何 provider、Git、label、comment 或 review 写入。先观察仓库并确认平台 CI、分支/标签保护及 provider 凭据后，再将仓库切换为 `draft-pr`。生产 `draft-pr` 写入需要 Linux、Podman 和固定摘要的 worker 镜像；`process` 沙箱模式仅用于单元测试和全部仓库均为 observe 的场景。

部署手册涵盖 systemd 服务、配置、`doctor` 检查、PostgreSQL 选项与回滚。接入清单涵盖 provider token、labels、required checks、需人工审批的部署 job 和 CI 权限要求。

## 文档与仓库

- [Steward 仓库](https://github.com/omagents/steward)
- [README 与最简配置](https://github.com/omagents/steward/blob/main/README.zh-cn.md)
- [设计规格](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [实施计划](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [部署手册](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) 与 [仓库接入清单](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [贡献指南](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) 与 [安全策略](https://github.com/omagents/steward/blob/main/SECURITY.md)
