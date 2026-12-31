+++
title = "Steward"
description = "面向 GitHub、Gitea 与 GitLab 的自托管多仓库维护 Agent，提供沙箱化 Pi worker、Draft 变更请求与 fail-closed 发布校验。"
+++

## 概览

[Steward](https://github.com/omagents/steward) 是自托管、单机部署的 GitHub / Gitea / GitLab 多仓库维护 Agent。配置 provider URL、类型、token 和明确的仓库允许清单后，Steward 可处理 Issue 实现、Issue 回复 / triage（`steward:reply`）、有上限的平台 CI 修复、Ready for review 转换、可信 PR/MR 评审、安全更新、周期性 janitor 清理，以及经过评审的 retro 提案。

**项目状态：** 已实现 MVP · 已发布。MVP 运行时、CLI 与离线测试已实现；已发布（v0.3.0），尚未通过 pilot。生产 draft-pr 写入仍需 real-Podman、对抗性验收与 openstor go/no-go 清单。生产 draft-pr 写入仍需 real-Podman、对抗性验收与 openstor go/no-go 清单。具体而言：MVP 运行时已在本仓库实现，并由 CI 在每次推送时验证——Python 3.12 与 3.13 上带 PostgreSQL 的单元/契约测试、使用交付镜像的真实 rootless-podman 沙箱测试、针对一次性 Gitea 1.22.6 和 GitLab CE 17.5.2 的真实 provider E2E，以及基于 kind 的 Helm chart E2E。部署仅支持 Helm chart 或 docker compose（没有 systemd unit；`pip install` 只是开发者工作流）。生产 `draft-pr` 写入剩余的两道闸门是对抗验收测试套件与 `docs/runbooks/pilot-openstor.md` 中的试点 go/no-go 清单。`v0.3.0` 是最新已发布版本（`v0.1.0` 为首个版本）；`:latest` 跟随发布，`:canary` 跟踪 `main`。

## 安全模型

- **平台 CI 保持外部运行。** Steward 不集成也不运行仓库 CI，只推送 `steward/` 分支、创建 Draft 变更请求，并通过平台 API 读取 check/pipeline 结果与可用的失败日志。Gitea 在 MVP 中不提供失败日志，因此相关修复会停止并交由人工处理，而不是猜测。
- **不可信 worker，可信 Publisher。** Pi worker 运行在 `--network=none` 的 Podman 沙箱中，没有 SCM token、daemon secret 或真实模型 key。daemon 侧的 egress proxy 持有上游凭据，并签发短期、按角色限权的代理 token。
- **fail-closed 发布校验。** 每次 push、ready 转换、review、reply 和 label 变更都重新执行授权、head、diff、敏感信息清理以及 quick-action/chat-ops 校验。任何不确定状态都会停止自动化，而不是猜测。
- **仅 Draft，人工合并。** Steward 从不 approve 或 merge。Retro 记忆默认待人工批准；retro 变更仅限于 prompts/docs 提案和待批准记忆。

## 运行模式

Steward 默认使用仅调用 API 的 `observe` 模式，不执行任何 provider、Git、label、comment 或 review 写入。先观察仓库并确认平台 CI、分支/标签保护及 provider 凭据后，再将仓库切换为 `draft-pr`。生产 `draft-pr` 写入需要交付容器镜像、嵌套 rootless Podman 和按 digest 固定的 worker 镜像；`process` 沙箱模式仅用于单元测试和全部仓库均为 observe 的场景。

本页即部署教程，依次涵盖安装、配置、验证、操作、升级与回滚、故障排查。[部署手册](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) 以完整的 token 权限与平台 CI 前置条件涵盖同样的步骤；[接入清单](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md) 涵盖每个仓库的 provider token、label、required checks、需人工审批的部署 job 和 CI 权限要求。

## 安装

Steward 以**单一容器镜像** `ghcr.io/omagents/steward` 交付，同时承担两种角色：可信的 daemon（Python 3.12 + steward + rootless Podman + Git，uid 10001）和不可信的 worker（Node + Pi + Git + `socat` + 出口 forwarder，即镜像的默认 entrypoint）。daemon 运行在自己的容器内，并通过**在 daemon 容器内嵌套 rootless Podman** 启动 worker（设计规格选项 B）。部署方式只有 Helm chart 或 docker compose；没有 systemd unit，`pip install` 只是开发者工作流，不是部署方式。

### 前置条件

- 一个 Kubernetes 集群（Helm）或 Docker 宿主机（compose），其 pod/容器可以**以特权模式（privileged）**运行并使用用户命名空间。嵌套 rootless Podman 会为每个 worker 挂载全新的 procfs/sysfs，而内核只允许在 daemon 容器自身的 `/proc` 和 `/sys` 完全可见时这样做；容器运行时默认在 `/proc` 下挂载的屏蔽/只读路径会导致挂载失败（`operation not permitted`）。因此 chart 与 compose 文件把 daemon 容器以 `privileged: true` 运行，而 daemon **进程**仍以非特权的 uid/gid 10001 运行。
- daemon 需要能访问 `ghcr.io` 镜像仓库，以便在首次使用时把 worker 镜像拉入自己的嵌套容器存储，除非 `/var/lib/steward` 卷已预先填充。
- 用于 `/var/lib/steward` 的持久卷（状态数据库、工单、记忆、worker 存储）：chart 默认创建 10Gi PVC；compose 使用命名卷 `steward-data`。
- provider token 和模型 API key，以 secret 形式提供（在 `steward.yaml` 中以 `env:NAME` 引用）。

### 镜像与标签

`ghcr.io/omagents/steward`：`:canary` 跟踪 `main`，每次推送都会发布（最新版本 `v0.3.0` 已发布）；发布（git tag `v*`）会发布 `:<version>` 和 `:latest`，以及 chart `ghcr.io/omagents/charts/steward:<version>`，chart 仅在发布时构建。生产环境请把 `agent.image`（worker 镜像，与 daemon 是同一制品）按 digest 固定：`ghcr.io/omagents/steward@sha256:...`。daemon 使用同一镜像（chart 中的 `image.tag`，compose 中的 `image:`）。

### 一行安装器

[`deploy/install.sh`](https://github.com/omagents/steward/blob/main/deploy/install.sh) 默认以 `observe` 模式启动 Steward，该模式只从 provider 读取，绝不写入仓库。它会渲染 `steward.yaml` 和 `docker-compose.yaml`，以 `0600` 权限写入 `.env` 且不回显 secret，校验配置，拉取镜像，运行 `steward db migrate`，用 `up -d` 启动 daemon，运行 `steward doctor`，并且可以安全地重复执行。

```bash
STEWARD_REPO_URL=... STEWARD_REPO_TOKEN=... STEWARD_MODEL_API_KEY=... curl -fsSL https://raw.githubusercontent.com/omagents/steward/main/deploy/install.sh | bash
```

一切都来自环境变量；不会有任何交互提示，也不会打印任何 secret。要允许写入，请在必填变量之外再加上 `STEWARD_MODE=draft-pr STEWARD_REQUIRED_CHECKS=<check names>`（必须通过的平台上 CI 检查名）重新运行，并通过 pilot go/no-go 清单。下方的 Helm 与 docker compose 仍是手动路径。

| 变量 | 必填 | 默认值 | 用途 |
| --- | --- | --- | --- |
| `STEWARD_REPO_URL` | 是 | — | 一个或多个仓库 URL，以空格分隔；每一项都会成为一个 `repos[]` 条目 |
| `STEWARD_REPO_TOKEN` | 是 | — | provider API token；写入 `.env` 并以 `env:STEWARD_REPO_TOKEN` 引用 |
| `STEWARD_MODEL_API_KEY` | 是 | — | 模型上游 key；写入 `.env` 并以 `env:STEWARD_MODEL_API_KEY` 引用 |
| `STEWARD_REQUIRED_CHECKS` | `draft-pr` 时必填 | — | 以空格分隔、必须通过的平台上 CI 检查名 |
| `STEWARD_MODE` | 否 | `observe` | `observe` 或 `draft-pr` |
| `STEWARD_PROVIDER` | 否 | `github` | `github`、`gitea` 或 `gitlab` |
| `STEWARD_PROVIDER_URL` | 否 | 该 provider 类型的公共实例（例如 `https://github.com`） | provider 基础 URL；Gitea 的默认值只是占位符 `https://gitea.example.com`，因此必须显式设置 |
| `STEWARD_IMAGE` | 否 | `ghcr.io/omagents/steward:canary` | daemon 与其 worker 共用的交付镜像 |
| `STEWARD_INSTALL_DIR` | 否 | `./steward` | 接收 `steward.yaml`、`docker-compose.yaml` 和 `.env` 的目录 |
| `STEWARD_NO_START` | 否 | 未设置 | `1` 表示只渲染文件并退出，不运行任何 docker 命令 |
| `STEWARD_MODEL_UPSTREAM_URL` | 否 | `https://api.openai.com` | `egress_proxy.model_upstream_url` |
| `STEWARD_API_PROTOCOL` | 否 | `openai-responses` | `agent.api_protocol` |
| `STEWARD_MODEL` | 否 | `gpt-5.4` | `agent.model` |
| `STEWARD_AGENT_PROVIDER` | 否 | `openai` | `agent.provider` |
| `STEWARD_LOG_LEVEL` | 否 | `info` | `server.log_level` |

### 使用 Helm

chart 仅在发布时以 OCI artifact 形式发布（`ghcr.io/omagents/charts/steward:<version>`）。用一份提供 daemon 配置、配置所引用的 secret 以及持久卷的 `values.yaml` 安装：

```bash
helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <v> -f values.yaml
kubectl get pods -l app.kubernetes.io/name=steward
kubectl exec deploy/steward -c steward -- steward doctor --config /etc/steward/steward.yaml
```

最简 `values.yaml`（默认值见 [`charts/steward/values.yaml`](https://github.com/omagents/steward/blob/main/charts/steward/values.yaml)）：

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

chart 部署的内容：

- 一个 `ConfigMap`，把 `config` 原样保存为 `steward.yaml`，只读挂载到 `/etc/steward/steward.yaml`；`secrets` 渲染为一个 `Secret`（或用 `existingSecret` 复用已有的 Secret）并注入容器环境变量，`config` 中的 `env:NAME` 引用即据此解析。
- 一个 `PersistentVolumeClaim`（`persistence`，默认 10Gi、`ReadWriteOnce`），挂载到 `/var/lib/steward`。
- 一个恰好一个副本的 `Deployment`（`Recreate`）——daemon 对自身状态持有单写者锁——以及一个 `db-migrate` initContainer，每次启动都运行 `steward db migrate --config /etc/steward/steward.yaml`，因此 daemon 与 `doctor` 总能找到已迁移的 schema。
- 容器启动命令 `steward run --config /etc/steward/steward.yaml`（镜像的默认 entrypoint 是 worker 角色），并设置 `automountServiceAccountToken: false`。

### 使用 docker compose

[`deploy/compose/docker-compose.yaml`](https://github.com/omagents/steward/blob/main/deploy/compose/docker-compose.yaml) 是完整的 compose 模型：同一镜像、`command: steward run --config /etc/steward/steward.yaml`、`STEWARD_CONFIG=/etc/steward/steward.yaml`、可选的 `.env` 文件（提供 `steward.yaml` 以 `env:NAME` 引用的 secret）、只读挂载到 `/etc/steward/steward.yaml` 的 `./steward.yaml`、挂载到 `/var/lib/steward` 的命名卷 `steward-data`、`shm_size: 256m`，以及 `privileged: true`。

```bash
mkdir -p ~/steward && cd ~/steward
curl -fsSLO https://raw.githubusercontent.com/omagents/steward/main/deploy/compose/docker-compose.yaml
# 生产环境请固定镜像 digest：编辑 docker-compose.yaml 中的 `image:`。
# 创建 ./steward.yaml（见下方“配置”）以及包含 env:NAME secret 的 .env：
#   STEWARD_GITHUB_TOKEN=...
#   STEWARD_MODEL_API_KEY=...
docker compose up -d
docker compose exec steward steward db migrate --config /etc/steward/steward.yaml
docker compose exec steward steward doctor --config /etc/steward/steward.yaml
```

compose 没有 initContainer，因此请在 `doctor` 之前自行运行 `steward db migrate`；如果运行中的 daemon 恰好持有写锁，该命令会报告锁错误，重试即可。

### 安全上下文要求

daemon 容器以 `privileged: true` 运行（chart 的 `securityProfile: privileged`，compose 的 `privileged: true`），并带有 `allowPrivilegeEscalation: true` 和 `SYS_ADMIN` 能力。原因在于嵌套运行时而非 daemon 本身：rootless Podman 必须为每个 worker 挂载全新的 procfs 与 sysfs，并写入 `/proc/sys` 下的 `ping_group_range`；当 daemon 容器自身的 `/proc` 带有屏蔽或只读子挂载（containerd 与 Docker 的默认行为）时，内核会拒绝这些挂载，表现为 `operation not permitted`（在 kind 上用 `crun` 和 `runc` 均可复现）。chart 的 `securityProfile: restricted` 仅适用于其 pod 没有屏蔽/只读 `/proc` 路径的运行时。

保持隔离的部分：

- daemon **进程**从不以 root 运行：pod 安全上下文为 `runAsNonRoot: true`、uid/gid 10001（`fsGroup` 10001），镜像中的 `steward` 用户拥有状态卷。
- worker 容器不继承 daemon 的任何特权：它们通过嵌套 rootless Podman 以 `--network=none` 运行，使用独立的用户命名空间，没有 SCM token、没有 daemon secret、没有真实模型 key——只挂载任务 workspace 和出口 Unix socket，且每次模型调用都携带短期代理 token。
- daemon pod 不挂载 service-account token（`automountServiceAccountToken: false`）；只有可信的、daemon 侧的 Publisher 会推送分支或调用 provider 写 API。

## 配置

daemon 配置是一份 `steward.yaml`（`version: 1`；参见 [`config/steward.example.yaml`](https://github.com/omagents/steward/blob/main/config/steward.example.yaml)）。在 chart 中它是 `config` 值（渲染为 ConfigMap）；在 compose 中它是 `./steward.yaml`。容器内的状态路径必须位于持久卷上（`/var/lib/steward/...`），不能放在家目录下。

secret 一律引用而非内联：`env:NAME` 读取容器环境变量（Helm 的 `secrets`/`existingSecret`，compose 的 `.env`），`file:/path` 读取容器内的文件，字面量虽被接受但会告警。非回环地址的 provider 与上游 URL 必须使用 HTTPS，且不得内嵌凭据。

```yaml
version: 1

server:
  name: steward
  state_dir: /var/lib/steward/state   # 工单、记忆、SQLite 数据库、worker 存储、写锁
  poll_interval_seconds: 60
  log_level: info

storage:
  backend: sqlite                      # sqlite（默认）或 postgres
  sqlite_path: /var/lib/steward/state/state.db
  # postgres_dsn: env:STEWARD_DATABASE_URL   # backend 为 postgres 时必填

providers:                             # github | gitea | gitlab
  - name: github
    type: github
    url: https://github.com
    auth_type: token                   # token（所有 provider）或 github_app（仅 GitHub）
    token: env:STEWARD_GITHUB_TOKEN
    # auth_type: github_app
    # app_id: 123456
    # installation_id: 789012
    # private_key: file:/etc/steward/github-app.pem
  - name: gitea
    type: gitea
    url: https://gitea.example.com
    token: env:STEWARD_GITEA_TOKEN
    wip_prefixes: ["WIP: ", "[WIP] "]  # 必须与服务端 WORK_IN_PROGRESS_PREFIXES 一致
  - name: gitlab
    type: gitlab
    url: https://gitlab.example.com
    token: env:STEWARD_GITLAB_TOKEN

agent:
  runtime: pi-rpc
  sandbox: podman                      # 所有 draft-pr 仓库必需；process 仅用于 observe/测试
  image: ghcr.io/omagents/steward@sha256:<digest>   # 交付镜像本身；固定 digest
  container_uid: 10001
  container_gid: 10001
  container_socket_path: /var/lib/steward/state/run/egress.sock   # worker 访问出口代理的 socket
  provider: openai                     # 上游/鉴权 provider
  api_protocol: openai-responses       # openai-completions | openai-responses | anthropic-messages
  model: gpt-5.4
  model_proxy_url: http://127.0.0.1:18765   # 容器内 forwarder；仅 origin，不带 /v1
  proxy_token_ttl_seconds: 3600        # worker 只持有短期代理 token
  max_patch_bytes: 2097152
  max_worker_output_bytes: 8388608
  timeout_seconds: 3600

egress_proxy:
  socket_path: /var/lib/steward/state/run/egress.sock   # 由 daemon 在状态目录旁创建
  model_upstream_url: https://api.openai.com             # 仅 origin
  model_upstream_token: env:STEWARD_MODEL_API_KEY
  model_auth_header: Authorization      # Authorization 或 x-api-key
  max_requests_per_task: 100
  max_total_tokens_per_task: 500000
  max_response_bytes_per_task: 16777216
  model_allowed_methods_paths:
    - [POST, /v1/chat/completions]
    - [POST, /v1/responses]
    - [POST, /v1/messages]
  osv_upstream_url: https://api.osv.dev
  osv_proxy_prefix: /osv
  osv_allowed_methods_paths:
    - [POST, /v1/query]
    - [POST, /v1/querybatch]
    - [GET, /v1/vulns/*]
  allowed_routes: [model, osv]          # 仅推理与 OSV

retro:
  enabled: false                        # 为 true 时 target_repo 必须是已配置仓库的 key
  target_repo: ""
  interval_days: 7

repos:
  - url: https://github.com/openstor/openstor   # host 必须与所指 provider 一致
    provider: github
    language: go
    mode: observe                       # observe | draft-pr；先从 observe 开始
    required_checks: [test]             # draft-pr 要求非空 required_checks（或 allow_empty_required_checks: true）
    approval_gated_checks: []           # 需人工审批的部署/secret job；不得与 required_checks 重叠
    non_blocking_checks: []             # 信息性检查；不得与 required_checks 重叠
    review: false                       # 默认关闭；仅 steward/ 分支和 allowed_authors，绝不包括 fork
    review_draft: false
    allowed_authors: []                 # 例如 [duanhongyi]
    security:                           # OSV 安全更新
      ecosystem: none                   # go | python | node | helm | docker | none
      feeds: [osv]
      interval_hours: 168
    janitor: false                      # 周期性小重构
    janitor_interval_hours: 168
    protected_paths: []
```

加载器（`src/steward/config.py`）强制的关键规则：`version` 必须为 `1`；`providers[].type` 取 `github`、`gitea`、`gitlab` 之一；`auth_type` 对所有 provider 均为 `token`，只有 GitHub 可用 `github_app`（此时需要 `app_id`、`installation_id` 和 `private_key`）；`repos[].provider` 必须指向已配置的 provider，且仓库 host 必须与其一致；`mode` 取 `observe` 或 `draft-pr`，`draft-pr` 要求 `agent.sandbox: podman`，并且除非 `allow_empty_required_checks: true`，否则 `required_checks` 不能为空；`agent.sandbox` 取 `podman` 或 `process`；`agent.api_protocol` 取上述三者之一；`egress_proxy.socket_path`、`model_upstream_url` 和 `model_upstream_token` 为必填；`storage.backend` 取 `sqlite` 或 `postgres`（后者需要 `postgres_dsn`）；`retro.enabled` 要求 `retro.target_repo` 是已配置仓库的 key；任何层级的未知键都会被拒绝。`agent.image` 不带 `@sha256:` digest，以及字面量 secret，会带告警加载。

启动前先校验：

```bash
steward validate-config --config /etc/steward/steward.yaml
```

它会打印所有告警，然后输出 `configuration valid: <n> provider(s), <m> repositor(y/ies)`；出错时以退出码 1 结束并给出第一条 `config error`。

## 验证

在 `steward db migrate` 之后，在 daemon 容器内运行 `steward doctor`——Helm 用 `kubectl exec deploy/steward -c steward -- steward doctor --config /etc/steward/steward.yaml`，compose 用 `docker compose exec steward steward doctor --config /etc/steward/steward.yaml`。只有所有检查通过它才以退出码 0 结束，并逐项打印一行结果：

- **Schema 迁移状态**——`database schema version <n> is current`，或 `database schema is not migrated ...; run `steward db migrate``（该检查本身从不执行 DDL）。
- **Provider 认证**——用平台校验每个 provider token（`provider <name>: authenticated as <login>`）；GitHub App 认证会解析 installation 的 bot 身份。
- **仓库探测**——通过 provider API 探测每个 `repos[]` 条目：仓库元数据、check/status/日志读取能力（GitHub：`check-runs`、commit status、Actions run；私有仓库上 `check-runs` 返回 403 会使检查失败）、GitHub 上 Actions workflow 的默认权限，以及 GitLab 上的受保护标签。API 无法验证的内容会以告警标出。
- **固定 worker 镜像中 Pi CLI 的隔离参数**——通过嵌套 rootless 运行时执行 `podman run --rm --network=none <agent.image> pi --help`（首次会拉取 worker 镜像），输出必须包含强制参数（`--mode`、`--no-session`、`--no-context-files`、`--no-extensions`、`--no-skills`、`--tools`）。
- **模型代理冒烟检查**——在 `egress_proxy.socket_path` 旁的独立 socket 上启动一个临时出口代理，签发并撤销一个代理 token，然后删除该 socket；`doctor` 从不向上游发送真实模型 key。
- **Retro 提示**——设置 `retro.enabled` 时，提醒目标仓库的 required checks 必须在 Draft 变更请求上运行。

仅 observe 且 `agent.sandbox: process` 的配置会跳过 Podman/Pi 检查。

## 操作

daemon 即 `steward run --config /etc/steward/steward.yaml`（chart 与 compose 都以它启动）；`steward run --once` 执行一次轮询并打印 JSON 摘要。以下命令都接受 `--config <path>`（也可由 `STEWARD_CONFIG` 提供），并通过 `kubectl exec` 或 `docker compose exec` 在容器内运行。

```bash
steward ticket list --config /etc/steward/steward.yaml        # work key、kind、status、attempt、reset generation
steward scan --once --kind issue --config /etc/steward/steward.yaml   # 只读：列出候选工作，不写 provider
```

- `steward ticket list` 显示每个工单的状态（`needs_human`、`superseded`、`waiting_ci` 等）、attempt 与 reset generation，以及依赖评审工单的 verdict。
- `steward scan [--once] [--kind issue|reply|ci-fix|ready|review|dep-review|janitor|security|retro]` 读取已配置的 provider，打印候选工作项的 JSON 列表及错误；它不向平台或工单库写入任何内容。
- 已停止的工作需要操作者显式重置：`steward ticket reset --work-key <key> --config ...`（当远端分支 head 与最近发布的 head 不同时加 `--adopt-head <sha>`；要在已关闭但未合并的变更请求之后重新实现时加 `--reopen-closed-cr`），以及 `steward ticket adopt-head --repo <repo_key> --cr <n> --sha <sha> --config ...` 用于记录人工推送。[部署手册](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) 记录了确切规则（必须先移除 `steward:needs-human`/`steward:skip`，活跃工单不能重置，已合并的变更请求永远不会重新打开）。
- Retro 记忆是数据而非权威：`steward memory list --pending`、`steward memory approve --id <id>`、`steward memory reject --id <id>`、`steward memory search <query>`、`steward memory export --dir <dir>`；只有已批准的条目才会注入 prompt。`steward retro --once` 运行一个 retro 周期。[Retro 手册](https://github.com/omagents/steward/blob/main/docs/runbooks/retro-and-evolution.md) 介绍评审流程。
- `steward run --once`、`steward retro --once` 和 `steward db migrate` 会获取 daemon 的单写者锁（`state_dir` 中的 `steward.lock`）。不要在 daemon 处于周期中时运行它们：先把 Deployment 缩容为零（`kubectl scale deployment/steward --replicas=0`）或执行 `docker compose stop steward`，完成后再恢复。

各内容的位置：

- daemon 输出进入容器的 stdout/stderr：`kubectl logs -f deploy/steward` 或 `docker compose logs -f steward`。没有单独的 daemon 日志文件。
- 所有需要持久化的内容都在 `/var/lib/steward` 卷上：`server.state_dir`（SQLite 数据库、工单、记忆、写锁、出口 socket，以及各仓库的 worker workspace 和其中的任务产物）、worker 镜像的嵌套容器存储；使用 PostgreSQL 时，只有状态数据库迁移到 `storage.postgres_dsn`。
- 新仓库先以 `mode: observe` 加入，在日志中确认 `steward scan --once` 和一个完整轮询周期正常，再按[试点手册](https://github.com/omagents/steward/blob/main/docs/runbooks/pilot-openstor.md)切换到 `draft-pr`。

## 升级与回滚

- **Helm。** 固定 chart 版本并有意识地升级：`helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <new-v> -f values.yaml`（同时更新 `image.tag` 和 `agent.image` 的 digest）。`db-migrate` initContainer 每次启动都会运行。回滚使用 `helm history steward` 和 `helm rollback steward <revision>`；如需在不丢失状态的前提下停止，执行 `kubectl scale deployment/steward --replicas=0`（PVC 会保留）。
- **docker compose。** 把 `image:` 改为新的按 digest 固定的 release 版本并执行 `docker compose up -d`，然后执行 `docker compose exec steward steward db migrate --config /etc/steward/steward.yaml`。回滚时恢复上一个镜像 digest 并再次执行 `docker compose up -d`；`docker compose stop steward` 停止 daemon 并保留 `steward-data` 卷。
- **worker 镜像。** `agent.image` 的升级与回滚独立进行：把它指向新的或先前的 digest 并重启 daemon；daemon 会在首次使用时把它拉入嵌套存储。
- **紧急停止。** 把所有仓库改为 `mode: observe` 并重启，或从 `repos` 中移除该仓库；给 Issue 或变更请求加上 `steward:skip` 或 `steward:needs-human` 以停止其工作。轮换 token 意味着更新 chart 的 `secrets`/`existingSecret` 或 compose 的 `.env` 并重启。

## 故障排查

- **嵌套 Podman 在挂载 `/proc` 或 `/sys` 时报 `operation not permitted`。** daemon 容器对嵌套运行时而言特权不足：内核只允许 rootless Podman 在 daemon 容器自身的 `/proc` 和 `/sys` 完全可见时挂载全新的 procfs/sysfs。请保留 chart 的 `securityProfile: privileged`（`privileged: true`、`allowPrivilegeEscalation: true`、`SYS_ADMIN`）和 compose 文件的 `privileged: true`；只有在 pod 没有屏蔽/只读 `/proc` 路径的运行时上，`securityProfile: restricted` 才是替代方案。在这种状态下 `doctor` 会在 Pi CLI 检查处 fail closed。
- **无法拉取 worker 镜像（`doctor` 报 `could not run 'pi --help' inside the pinned image`，或嵌套拉取被拒绝）。** daemon 需要能访问 `ghcr.io`，且 `ghcr.io/omagents/steward` 包必须对拉取方可读：私有包无法匿名拉取。请把包设为公开（或把镜像预填充到 `/var/lib/steward` 卷），并为 daemon pod 自身的镜像在 chart 中配置 `image.pullSecrets`。可用 `kubectl exec deploy/steward -c steward -- podman pull <agent.image>` 验证。
- **从其他主机访问 GitLab 的 `/-/readiness` 或 `/-/health` 返回 403。** GitLab 默认把 readiness/health 端点限制在 `127.0.0.0/8`；来自其他地址的探测需要在 `gitlab.rb` 中通过 `gitlab_rails['monitoring_whitelist']` 放行。这只影响你自己的 GitLab 监控，不影响 Steward 的 API 调用（后者使用带 token 的 `/api/v4`）。
- **`doctor` 或 `scan` 报 `database schema is not migrated ... run `steward db migrate``。** schema 落后了：使用 chart 时 `db-migrate` initContainer 会在每次启动时应用迁移（查看 `kubectl logs <pod> -c db-migrate`）；使用 compose 时执行 `docker compose exec steward steward db migrate --config /etc/steward/steward.yaml`，若在 daemon 周期中报告锁错误则重试。`doctor` 和 `scan` 从不自行迁移。
- **推送后 GitLab 变更请求的 diff 或 pipeline 缺失。** GitLab 异步（Sidekiq）计算 MR diff 和 head pipeline 关联：diff 端点可能短暂返回 500 或没有条目，`head_pipeline` 也可能短暂为空。有界等待后重试属于正常现象；遇到折叠或过大的 diff 时，Steward 会 fail closed 而不是猜测。
- **`steward run --once`、`steward retro --once` 或 `steward db migrate` 报 `lock error`。** 另一个进程持有单写者锁。请停止 daemon（`kubectl scale deployment/steward --replicas=0` 或 `docker compose stop steward`），运行命令，然后恢复 daemon。
- **启动时报 `config error`。** 加载器会拒绝未知键、非回环地址的非 HTTPS URL、URL 中内嵌的凭据、引用了未设置变量的 `env:NAME`，以及没有 `agent.sandbox: podman` 或没有 `required_checks` 的 `draft-pr` 仓库。运行 `steward validate-config --config /etc/steward/steward.yaml` 查看确切信息。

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

## 状态报告接收端

Steward 可以在专门的仓库中维护一个面向运维的状态 issue。报告是单向输出的：Steward 重写一个概览 issue，并为每个需要人工处理的条目创建一个追踪 issue，从不读取评论或命令。

```yaml
status_reports:
  drycc-status:
    provider: github                # provider name, as in repos[]
    repo: https://github.com/drycc/steward-status
    issue_title: Steward status     # default
    min_interval_seconds: 300       # minimum seconds between overview rewrites
    # webhook:                      # optional chat sink; absent = disabled
    #   url: env:STEWARD_STATUS_WEBHOOK_URL   # secret reference; https for non-loopback hosts, no redirects
    #   format: slack               # slack (default) | json
    #   events: [overview, track_open, track_close]   # default: all three

repos:
  - url: https://github.com/drycc/steward-status
    provider: github
    mode: draft-pr                  # status repository; not scanned, runs no workers
  - url: https://github.com/drycc/builder
    provider: github
    mode: observe
    status_report: drycc-status     # report this repository under this alias
```

- `status_reports` 的别名按 provider **名称**指定（不同于按 provider 类型分组的 `dependency_bots`）。每个别名必须被至少一个仓库引用；没有任何仓库引用的别名在加载配置时被拒绝。
- 状态仓库必须是白名单中的 `draft-pr` 仓库。它不受 worker 安全要求（`required_checks`、`agent.sandbox: podman`）约束，且不得带有维护类设置（`review`、`janitor`、`security.ecosystem`、`dependency_review`）。
- 受众策略：状态仓库的可见范围必须不比任何向其报告的仓库更宽。报告包含仓库名、ticket 类型与状态、链接，以及经过净化的标题和原因——绝不含密钥。
- 行为：仅当可报告状态发生变化时才重写概览，且每 `min_interval_seconds` 至多一次。追踪 issue 的标题为 `[needs human] ...`，当条目不再需要人工处理时关闭；被人工关闭后不会重新打开。`steward status [--alias <name>] [--json]` 以只读方式渲染报告；`steward doctor` 列出每个别名及其概览 issue 状态。
- 可选聊天 webhook：`status_reports.<alias>.webhook` 在每次状态变化（`overview`、`track_open`、`track_close`）时向 Slack 兼容（默认 `format: slack`）或通用 JSON 端点发送一条消息。事件至多发送一次，且人工关闭的 issue 不发送；载荷只包含仓库 key、数量、链接和关闭原因——绝不包含 issue 标题或 ticket 原因。URL 视为密钥（推荐 `env:`/`file:`；非 loopback 必须 HTTPS、不跟随重定向、10 秒超时），只有 daemon 会调用它。聊天频道同样适用受众策略。

## 文档与仓库

- [Steward 仓库](https://github.com/omagents/steward)
- [README 与最简配置](https://github.com/omagents/steward/blob/main/README.zh-cn.md)
- [设计规格](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [实施计划](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [部署手册](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) 与 [仓库接入清单](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [openstor 试点 go/no-go 清单](https://github.com/omagents/steward/blob/main/docs/runbooks/pilot-openstor.md) 与 [provider 真实 E2E 手册](https://github.com/omagents/steward/blob/main/docs/runbooks/provider-e2e.md)
- [贡献指南](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) 与 [安全策略](https://github.com/omagents/steward/blob/main/SECURITY.md)
