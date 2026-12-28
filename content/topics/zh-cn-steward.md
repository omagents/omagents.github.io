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

Steward 默认使用仅调用 API 的 `observe` 模式，不执行任何 provider、Git、label、comment 或 review 写入。先观察仓库并确认平台 CI、分支/标签保护及 provider 凭据后，再将仓库切换为 `draft-pr`。生产 `draft-pr` 写入需要交付容器镜像、嵌套 rootless Podman 和按 digest 固定的 worker 镜像；`process` 沙箱模式仅用于单元测试和全部仓库均为 observe 的场景。

部署手册涵盖 Helm chart 与 docker compose 部署、配置、`doctor` 检查、PostgreSQL 选项与回滚。接入清单涵盖 provider token、labels、required checks、需人工审批的部署 job 和 CI 权限要求。

## 部署

Steward 以**单一容器镜像** `ghcr.io/omagents/steward` 交付，同时承担两种角色：可信的 daemon（Python 3.12 + steward + rootless Podman + Git，uid 10001）和不可信的 worker（Node + Pi + Git + `socat` + 出口 forwarder，即镜像的默认 entrypoint）。daemon 运行在自己的容器内，并通过**在 daemon 容器内嵌套 rootless Podman** 启动 worker（设计规格选项 B）。部署方式只有 Helm chart 或 docker compose；没有 systemd unit，`pip install` 只是开发者工作流，不是部署方式。

**镜像标签：** 每次推送到 `main` 都会发布 `ghcr.io/omagents/steward:canary`；发布（git tag `v*`）会发布 `ghcr.io/omagents/steward:<version>` 和 `:latest`，以及 chart `ghcr.io/omagents/charts/steward:<version>`。chart 仅在发布时构建。生产环境将 `agent.image`（worker 镜像，与 daemon 是同一制品）按 digest 固定：`ghcr.io/omagents/steward@sha256:...`。

### Helm chart

```bash
helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <v> -f values.yaml
kubectl logs -f deploy/steward
```

最简 `values.yaml`（默认值见 `charts/steward/values.yaml`）：

```yaml
image:
  repository: ghcr.io/omagents/steward
  tag: <v>                       # release version; :canary tracks main
config: |                        # rendered verbatim into a ConfigMap at /etc/steward/steward.yaml
  version: 1
  server:
    state_dir: /var/lib/steward/state
  storage:
    backend: sqlite
    sqlite_path: /var/lib/steward/state/state.db
  providers: []
  agent:
    sandbox: podman
    image: ghcr.io/omagents/steward@sha256:<digest>   # same image as the daemon; pinned by digest
  repos: []
secrets:                         # referenced from config as env:NAME (or use existingSecret)
  STEWARD_MODEL_API_KEY: ...
persistence:
  enabled: true
  size: 10Gi
```

### docker compose

```bash
docker compose -f deploy/compose/docker-compose.yaml up -d
```

compose 文件把 `./steward.yaml` 只读挂载到 `/etc/steward/steward.yaml`，从 `.env` 读取 secret（供 `env:NAME` 引用），状态保存在 `steward-data` 卷的 `/var/lib/steward`。生产环境请按 digest 固定镜像。

### 安全上下文（选项 B）

嵌套 rootless Podman 要求 daemon 容器以 `privileged: true` 运行，使其能够在 `/proc` 完全可见的环境中承载嵌套容器。daemon 进程仍以 uid/gid 10001 运行；worker 容器使用独立命名空间，以 `--network=none` 运行且不持有 SCM 或 daemon 凭据。chart 与 Compose 默认使用这一 privileged 配置；交付打包不会取消生产验收与 openstor pilot 门槛。

## 依赖更新兼容性评审

Steward 可以评审由 Dependabot、Renovate 等 bot 账号发起的依赖升级变更请求。该功能为可选项，默认关闭。为仓库启用后，Steward 会筛选作者在已配置 bot 列表中、处于打开且未合并状态的非 fork 变更请求；对于只改动依赖清单（manifest）和 lockfile 的变更请求，给出基于证据的 `compatible` / `incompatible` / `unverifiable` 结论。证据是确定性的：daemon 执行的对齐分组以及 engines / peer 依赖约束检查，再加上 manifest 和 lockfile 的 diff。release notes 不作为证据。

配置项：

- `dependency_bots` —— 顶层 bot 作者列表，只声明一次，由各仓库按名称引用。每个别名按 provider **类型**（`github`、`gitea`、`gitlab`）分组，因为各平台的 bot 登录名不同。别名缺少引用仓库对应 provider 类型的列表时，加载配置失败；没有任何仓库引用的别名会被视为无效配置而拒绝。
- `dependency_review.enabled` —— 默认 `false`。启用时要求同一仓库设置 `review: true`。
- `dependency_review.authors` —— `dependency_bots` 中的别名，或用于单仓库部署的内联非空 bot 登录名列表。
- `dependency_review.post_comment` —— 默认 `false`：结论只保存在本地 ticket 上。设为 `true` 时，结论以一条 review comment 发布。
- `dependency_review.groups` —— 对齐与约束规则。每个分组包含 `name`（仓库内唯一）、`packages`（精确的包标识，不支持通配符）、`require_aligned: true`（所有包在改动的 manifest 中必须解析为同一个版本），以及可选的 `engines` 映射（engine 键 → 同一分组内的包）。
- `dependency_review.max_manifest_paths`（默认 `20`）与 `dependency_review.max_manifest_bytes`（默认 `1048576`）—— 改动的 manifest 路径数超过该上限时拒绝分类；manifest 超过该字节上限时拒绝读取。

该结论仅为建议，永远不会 approve 或合并变更请求。Steward 从不编写 lockfile；lockfile 随变更请求一起提供。bot 列表独立于 `allowed_authors`——后者授权对任意 diff 的常规评审——请勿将 bot 账号加入 `allowed_authors`。依赖评审从不添加或移除 label；fork 以及非 bot 作者的变更请求永远不会走这条评审路径。

## 文档与仓库

- [Steward 仓库](https://github.com/omagents/steward)
- [README 与最简配置](https://github.com/omagents/steward/blob/main/README.zh-cn.md)
- [设计规格](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [实施计划](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [部署手册](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) 与 [仓库接入清单](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [贡献指南](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) 与 [安全策略](https://github.com/omagents/steward/blob/main/SECURITY.md)
