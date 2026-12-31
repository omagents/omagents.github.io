+++
title = "Steward"
description = "GitHub, Gitea, GitLab을 위한 자체 호스팅 멀티 리포지토리 유지보수 에이전트. 샌드박스 Pi worker, Draft 변경 요청, fail-closed 게시 검증을 제공합니다."
+++

## 개요

[Steward](https://github.com/omagents/steward)는 자체 호스팅 단일 머신용 GitHub / Gitea / GitLab 멀티 리포지토리 유지보수 에이전트입니다. 프로바이더 URL, 유형, token, 명시적 리포지토리 허용 목록을 구성하면 Issue 구현, Issue 응답 / triage(`steward:reply`), 횟수 제한이 있는 플랫폼 CI 수정, Ready for review 전환, 신뢰할 수 있는 PR/MR 리뷰, 보안 업데이트, 주기적 janitor 정리, 검토된 retro 제안을 처리합니다.

**프로젝트 상태:** 구현된 MVP · 공개됨. MVP 런타임, CLI, 오프라인 테스트가 구현되었고 공개되었습니다(v0.3.0). pilot은 완료되지 않았습니다. 프로덕션 draft-pr 쓰기에는 real-Podman, 적대적 수용 검사, openstor go/no-go 체크리스트가 필요합니다. 프로덕션 draft-pr 쓰기에는 real-Podman, 적대적 수용 검사, openstor go/no-go 체크리스트가 필요합니다. 자세히는, MVP 런타임은 이 저장소에 구현되어 있으며 push마다 CI로 검증됩니다. Python 3.12와 3.13에서 PostgreSQL을 사용하는 단위/계약 테스트, 배포 이미지를 사용한 실제 rootless-podman 샌드박스 테스트, 일회용 Gitea 1.22.6 및 GitLab CE 17.5.2에 대한 실제 공급자 E2E, kind 기반 Helm chart E2E입니다. 배포는 Helm chart 또는 docker compose만 지원됩니다(systemd unit은 없으며 `pip install`은 개발자 워크플로입니다). 프로덕션 `draft-pr` 쓰기에 남은 두 가지 관문은 적대적 수용 테스트 스위트와 `docs/runbooks/pilot-openstor.md`의 파일럿 go/no-go 체크리스트입니다. 최신 공개 릴리스는 `v0.3.0`입니다(첫 릴리스는 `v0.1.0`). `:latest`는 릴리스를 따르고 `:canary`는 `main`을 추적합니다.

## 안전 모델

- **플랫폼 CI는 외부에 유지됩니다.** Steward는 리포지토리 CI를 통합하거나 실행하지 않습니다. `steward/` 브랜치를 push하고 Draft 변경 요청을 생성하며, 프로바이더 API를 통해 check/pipeline 결과와 사용 가능한 실패 로그만 읽습니다. MVP에서는 Gitea 실패 로그를 사용할 수 없으므로 관련 수정은 추측하지 않고 사람의 검토를 위해 중지됩니다.
- **신뢰할 수 없는 worker, 신뢰할 수 있는 Publisher.** Pi worker는 `--network=none` Podman 샌드박스에서 실행되며 SCM token, daemon 비밀 정보, 실제 모델 키가 없습니다. daemon 측 egress proxy가 업스트림 자격 증명을 보유하고 단기·역할 제한 프록시 token을 발급합니다.
- **fail-closed 게시 검증.** 모든 push, ready 전환, review, reply, label 변경은 최신 권한 부여, head, diff, 정제, quick-action/chat-ops 검증을 다시 수행합니다. 불확실한 상태에서는 추측하지 않고 자동화를 중지합니다.
- **Draft만, 병합은 사람이.** Steward는 approve나 merge를 하지 않습니다. Retro 메모리는 사람이 승인할 때까지 보류되며, retro 변경은 prompts/docs 제안과 보류 메모리로 제한됩니다.

## 운영 모델

Steward는 기본적으로 API만 사용하는 `observe` 모드이며 프로바이더, Git, label, comment, review 쓰기를 수행하지 않습니다. 리포지토리를 관찰하고 플랫폼 CI, 브랜치/태그 보호, 프로바이더 자격 증명을 확인한 뒤 `draft-pr`로 전환합니다. 프로덕션 `draft-pr` 쓰기는 배포 컨테이너 이미지, 중첩 rootless Podman, digest로 고정한 worker 이미지가 필요합니다. `process` 샌드박스 모드는 단위 테스트와 모든 리포지토리 observe 구성 전용입니다.

이 페이지가 배포 튜토리얼입니다: 설치, 구성, 검증, 운영, 업그레이드와 롤백, 문제 해결 차례로 설명합니다. [배포 런북](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md)은 동일한 단계를 token 권한과 플랫폼 CI 사전 조건까지 포함해 다루며, [온보딩 체크리스트](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)는 각 리포지토리의 프로바이더 token, label, required checks, 사람 승인이 필요한 배포 job, CI 권한 요구 사항을 다룹니다.

## 설치

Steward는 **하나의 컨테이너 이미지** `ghcr.io/omagents/steward`로 배포되며, 신뢰할 수 있는 daemon(Python 3.12 + steward + rootless Podman + Git, uid 10001)과 신뢰할 수 없는 worker(Node + Pi + Git + `socat` + egress forwarder, 이미지의 기본 entrypoint) 역할을 모두 담당합니다. daemon은 자체 컨테이너 안에서 실행되고, **daemon 컨테이너 안에 중첩된 rootless Podman**으로 worker를 시작합니다(설계 사양 옵션 B). 배포 방법은 Helm chart 또는 docker compose뿐이며, systemd unit은 없고 `pip install`은 개발자 워크플로일 뿐 배포 방법이 아닙니다.

### 사전 조건

- pod/컨테이너를 **특권 모드(privileged)**와 사용자 네임스페이스로 실행할 수 있는 Kubernetes 클러스터(Helm) 또는 Docker 호스트(compose). 중첩 rootless Podman은 worker마다 새로운 procfs/sysfs를 마운트하는데, 커널은 daemon 컨테이너 자체의 `/proc`와 `/sys`가 완전히 보일 때만 이를 허용합니다. 컨테이너 런타임이 기본적으로 `/proc` 아래에 마운트하는 마스크된/읽기 전용 경로가 있으면 마운트가 실패합니다(`operation not permitted`). 따라서 chart와 compose 파일은 daemon 컨테이너를 `privileged: true`로 실행하지만, daemon **프로세스** 자체는 여전히 비특권 uid/gid 10001로 실행됩니다.
- daemon에서 `ghcr.io`로의 레지스트리 접근. `/var/lib/steward` 볼륨을 미리 채워 두지 않은 경우, 처음 사용할 때 worker 이미지를 중첩 컨테이너 저장소로 pull하기 위해 필요합니다.
- `/var/lib/steward`용 영구 볼륨(상태 데이터베이스, 티켓, 메모리, worker 저장소). chart는 기본적으로 10Gi PVC를 만들고, compose는 이름 있는 볼륨 `steward-data`를 사용합니다.
- 프로바이더 token과 모델 API 키. secret으로 제공합니다(`steward.yaml`에서 `env:NAME` 참조).

### 이미지와 태그

`ghcr.io/omagents/steward`: `:canary`는 `main`을 추적하며 push마다 공개됩니다(최신 릴리스 `v0.3.0` 공개됨). 릴리스(git tag `v*`)에서는 `:<version>`과 `:latest`, 그리고 chart `ghcr.io/omagents/charts/steward:<version>`이 공개되며, chart는 릴리스 시에만 빌드됩니다. 프로덕션에서는 `agent.image`(worker 이미지, daemon과 동일한 아티팩트)를 digest로 고정합니다: `ghcr.io/omagents/steward@sha256:...`. daemon도 같은 이미지를 사용합니다(chart의 `image.tag`, compose의 `image:`).

### 원라인 설치 스크립트

[`deploy/install.sh`](https://github.com/omagents/steward/blob/main/deploy/install.sh)는 기본적으로 `observe` 모드로 Steward를 시작하며, 이 모드는 provider에서만 읽고 저장소에 절대 쓰지 않습니다. `steward.yaml`과 `docker-compose.yaml`을 렌더링하고, secret을 출력하지 않으면서 `.env`를 `0600` 모드로 작성하고, 구성을 검증하며, 이미지를 pull하고, `steward db migrate`를 실행하고, `up -d`로 daemon을 시작하고, `steward doctor`를 실행합니다. 다시 실행해도 안전합니다.

```bash
STEWARD_REPO_URL=... STEWARD_REPO_TOKEN=... STEWARD_MODEL_API_KEY=... curl -fsSL https://raw.githubusercontent.com/omagents/steward/main/deploy/install.sh | bash
```

모든 값은 환경 변수로 전달됩니다. 아무것도 입력을 요구하지 않으며 secret도 출력되지 않습니다. 쓰기를 허용하려면 필수 변수에 더해 `STEWARD_MODE=draft-pr STEWARD_REQUIRED_CHECKS=<check names>`(통과해야 하는 플랫폼 CI 검사 이름)를 지정해 다시 실행하고, pilot go/no-go 체크리스트를 통과하세요. 아래의 Helm과 docker compose는 계속 수동 경로로 제공됩니다.

| 변수 | 필수 | 기본값 | 용도 |
| --- | --- | --- | --- |
| `STEWARD_REPO_URL` | 예 | — | 하나 이상의 저장소 URL(공백으로 구분). 각 항목은 `repos[]` 항목이 됩니다 |
| `STEWARD_REPO_TOKEN` | 예 | — | provider API token. `.env`에 기록되고 `env:STEWARD_REPO_TOKEN`으로 참조됩니다 |
| `STEWARD_MODEL_API_KEY` | 예 | — | 모델 업스트림 키. `.env`에 기록되고 `env:STEWARD_MODEL_API_KEY`으로 참조됩니다 |
| `STEWARD_REQUIRED_CHECKS` | `draft-pr`일 때 필수 | — | 통과해야 하는 플랫폼 CI 검사 이름(공백으로 구분) |
| `STEWARD_MODE` | 아니요 | `observe` | `observe` 또는 `draft-pr` |
| `STEWARD_PROVIDER` | 아니요 | `github` | `github`, `gitea`, `gitlab` |
| `STEWARD_PROVIDER_URL` | 아니요 | 해당 provider 유형의 공개 인스턴스(예: `https://github.com`) | provider 기본 URL. Gitea의 기본값은 자리표시자 `https://gitea.example.com`뿐이므로 직접 설정하세요 |
| `STEWARD_IMAGE` | 아니요 | `ghcr.io/omagents/steward:canary` | daemon과 그 worker가 함께 사용하는 배포 이미지 |
| `STEWARD_INSTALL_DIR` | 아니요 | `./steward` | `steward.yaml`, `docker-compose.yaml`, `.env`가 생성되는 디렉터리 |
| `STEWARD_NO_START` | 아니요 | 설정 안 됨 | `1`이면 파일만 렌더링하고 종료하며 docker 명령을 실행하지 않습니다 |
| `STEWARD_MODEL_UPSTREAM_URL` | 아니요 | `https://api.openai.com` | `egress_proxy.model_upstream_url` |
| `STEWARD_API_PROTOCOL` | 아니요 | `openai-responses` | `agent.api_protocol` |
| `STEWARD_MODEL` | 아니요 | `gpt-5.4` | `agent.model` |
| `STEWARD_AGENT_PROVIDER` | 아니요 | `openai` | `agent.provider` |
| `STEWARD_LOG_LEVEL` | 아니요 | `info` | `server.log_level` |

### Helm으로 설치

chart는 릴리스 시에만 OCI 아티팩트로 공개됩니다(`ghcr.io/omagents/charts/steward:<version>`). daemon 구성, 구성이 참조하는 secret, 영구 볼륨을 제공하는 `values.yaml`로 설치합니다:

```bash
helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <v> -f values.yaml
kubectl get pods -l app.kubernetes.io/name=steward
kubectl exec deploy/steward -c steward -- steward doctor --config /etc/steward/steward.yaml
```

최소 `values.yaml`(기본값은 [`charts/steward/values.yaml`](https://github.com/omagents/steward/blob/main/charts/steward/values.yaml)):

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

chart가 배포하는 항목:

- `config`를 그대로 `steward.yaml`으로 담아 `/etc/steward/steward.yaml`에 읽기 전용으로 마운트하는 `ConfigMap`. `secrets`는 `Secret`으로 렌더링되어(또는 `existingSecret`으로 기존 Secret을 재사용) 컨테이너 환경 변수로 주입되며, `config` 안의 `env:NAME` 참조가 이를 해석합니다.
- `/var/lib/steward`에 마운트되는 `PersistentVolumeClaim`(`persistence`, 기본 10Gi, `ReadWriteOnce`).
- 레플리카를 정확히 하나만 가지는 `Deployment`(`Recreate`. daemon은 상태에 대해 단일 쓰기 잠금을 보유)와, 시작할 때마다 `steward db migrate --config /etc/steward/steward.yaml`을 실행하는 `db-migrate` initContainer. 따라서 daemon과 `doctor`는 항상 마이그레이션된 스키마를 찾습니다.
- 컨테이너 명령 `steward run --config /etc/steward/steward.yaml`(이미지의 기본 entrypoint는 worker 역할)과 `automountServiceAccountToken: false`.

### docker compose로 설치

[`deploy/compose/docker-compose.yaml`](https://github.com/omagents/steward/blob/main/deploy/compose/docker-compose.yaml)이 완전한 compose 모델입니다. 같은 이미지, `command: steward run --config /etc/steward/steward.yaml`, `STEWARD_CONFIG=/etc/steward/steward.yaml`, `steward.yaml`이 `env:NAME`으로 참조하는 secret을 담는 선택적 `.env` 파일, `/etc/steward/steward.yaml`로 읽기 전용 마운트되는 `./steward.yaml`, `/var/lib/steward`의 이름 있는 볼륨 `steward-data`, `shm_size: 256m`, `privileged: true`.

```bash
mkdir -p ~/steward && cd ~/steward
curl -fsSLO https://raw.githubusercontent.com/omagents/steward/main/deploy/compose/docker-compose.yaml
# 프로덕션에서는 이미지 digest를 고정하세요: docker-compose.yaml의 `image:`를 편집합니다.
# ./steward.yaml(아래 "구성" 참조)과 env:NAME이 참조하는 secret이 담긴 .env를 생성합니다:
#   STEWARD_GITHUB_TOKEN=...
#   STEWARD_MODEL_API_KEY=...
docker compose up -d
docker compose exec steward steward db migrate --config /etc/steward/steward.yaml
docker compose exec steward steward doctor --config /etc/steward/steward.yaml
```

compose에는 initContainer가 없으므로 `doctor` 전에 `steward db migrate`를 직접 실행하세요. 실행 중인 daemon이 일시적으로 쓰기 잠금을 보유하고 있으면 잠금 오류가 보고되며, 다시 시도하면 됩니다.

### 보안 컨텍스트 요구 사항

daemon 컨테이너는 `privileged: true`(chart의 `securityProfile: privileged`, compose의 `privileged: true`)로 실행되며 `allowPrivilegeEscalation: true`와 `SYS_ADMIN` capability를 가집니다. 이유는 daemon이 아니라 중첩 런타임에 있습니다. rootless Podman은 worker마다 새로운 procfs와 sysfs를 마운트하고 `/proc/sys` 아래의 `ping_group_range`를 써야 하는데, daemon 컨테이너 자체의 `/proc`에 마스크되거나 읽기 전용인 하위 마운트가 있으면(containerd와 Docker의 기본값) 커널이 이러한 마운트를 거부하며 `operation not permitted`로 나타납니다(kind에서 `crun`과 `runc` 모두로 확인됨). chart의 `securityProfile: restricted`는 마스크된/읽기 전용 `/proc` 경로가 없는 런타임에서만 사용할 수 있습니다.

격리 상태로 유지되는 부분:

- daemon **프로세스**는 절대 root로 실행되지 않습니다. pod 보안 컨텍스트는 `runAsNonRoot: true`, uid/gid 10001(`fsGroup` 10001)이며, 이미지의 `steward` 사용자가 상태 볼륨을 소유합니다.
- worker 컨테이너는 daemon의 어떤 권한도 상속하지 않습니다. 중첩 rootless Podman을 통해 `--network=none`으로 실행되며, 별도의 사용자 네임스페이스, SCM token 없음, daemon 비밀 정보 없음, 실제 모델 키 없음으로 동작합니다. 마운트되는 것은 작업 워크스페이스와 egress Unix 소켓뿐이며, 모든 모델 호출은 단기 프록시 token을 사용합니다.
- daemon pod는 서비스 계정 token을 마운트하지 않습니다(`automountServiceAccountToken: false`). 브랜치를 push하거나 프로바이더 쓰기 API를 호출할 수 있는 것은 신뢰할 수 있는 daemon 측 Publisher뿐입니다.

## 구성

daemon 구성은 하나의 `steward.yaml`입니다(`version: 1`; [`config/steward.example.yaml`](https://github.com/omagents/steward/blob/main/config/steward.example.yaml) 참조). chart에서는 `config` 값(ConfigMap으로 렌더링), compose에서는 `./steward.yaml`입니다. 컨테이너 안의 상태 경로는 영구 볼륨(`/var/lib/steward/...`)에 있어야 하며 홈 디렉터리 아래에 둘 수 없습니다.

secret은 인라인이 아니라 참조로 지정합니다. `env:NAME`은 컨테이너 환경 변수를 읽고(Helm의 `secrets`/`existingSecret`, compose의 `.env`), `file:/path`는 컨테이너 안의 파일을 읽으며, 리터럴 값은 경고와 함께만 허용됩니다. 루프백이 아닌 프로바이더 URL과 업스트림 URL은 HTTPS를 사용해야 하며 자격 증명을 포함할 수 없습니다.

```yaml
version: 1

server:
  name: steward
  state_dir: /var/lib/steward/state   # 티켓, 메모리, SQLite 데이터베이스, worker 저장소, 쓰기 잠금
  poll_interval_seconds: 60
  log_level: info

storage:
  backend: sqlite                      # sqlite(기본값) 또는 postgres
  sqlite_path: /var/lib/steward/state/state.db
  # postgres_dsn: env:STEWARD_DATABASE_URL   # backend가 postgres일 때 필수

providers:                             # github | gitea | gitlab
  - name: github
    type: github
    url: https://github.com
    auth_type: token                   # token(모든 프로바이더) 또는 github_app(GitHub만)
    token: env:STEWARD_GITHUB_TOKEN
    # auth_type: github_app
    # app_id: 123456
    # installation_id: 789012
    # private_key: file:/etc/steward/github-app.pem
  - name: gitea
    type: gitea
    url: https://gitea.example.com
    token: env:STEWARD_GITEA_TOKEN
    wip_prefixes: ["WIP: ", "[WIP] "]  # 서버 측 WORK_IN_PROGRESS_PREFIXES와 일치해야 함
  - name: gitlab
    type: gitlab
    url: https://gitlab.example.com
    token: env:STEWARD_GITLAB_TOKEN

agent:
  runtime: pi-rpc
  sandbox: podman                      # 모든 draft-pr 리포지토리에 필수. process는 observe/테스트 전용
  image: ghcr.io/omagents/steward@sha256:<digest>   # 배포 이미지 자체. digest 고정
  container_uid: 10001
  container_gid: 10001
  container_socket_path: /var/lib/steward/state/run/egress.sock   # worker가 egress proxy에 접속하는 소켓
  provider: openai                     # 업스트림/인증 프로바이더
  api_protocol: openai-responses       # openai-completions | openai-responses | anthropic-messages
  model: gpt-5.4
  model_proxy_url: http://127.0.0.1:18765   # 컨테이너 내 forwarder. origin만, /v1 접미사 없음
  proxy_token_ttl_seconds: 3600        # worker는 단기 프록시 token만 보유
  max_patch_bytes: 2097152
  max_worker_output_bytes: 8388608
  timeout_seconds: 3600

egress_proxy:
  socket_path: /var/lib/steward/state/run/egress.sock   # daemon이 상태 디렉터리 옆에 생성
  model_upstream_url: https://api.openai.com             # origin만
  model_upstream_token: env:STEWARD_MODEL_API_KEY
  model_auth_header: Authorization      # Authorization 또는 x-api-key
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
  allowed_routes: [model, osv]          # 추론과 OSV만

retro:
  enabled: false                        # true이면 target_repo는 구성된 리포지토리의 key여야 함
  target_repo: ""
  interval_days: 7

repos:
  - url: https://github.com/openstor/openstor   # host는 지정한 프로바이더와 일치해야 함
    provider: github
    language: go
    mode: observe                       # observe | draft-pr. observe로 시작
    required_checks: [test]             # draft-pr에는 비어 있지 않은 required_checks가 필요(또는 allow_empty_required_checks: true)
    approval_gated_checks: []           # 사람이 승인하는 배포/secret job. required_checks와 겹치면 안 됨
    non_blocking_checks: []             # 정보성 검사. required_checks와 겹치면 안 됨
    review: false                       # 기본 꺼짐. steward/ 브랜치와 allowed_authors만. fork는 제외
    review_draft: false
    allowed_authors: []                 # 예: [duanhongyi]
    security:                           # OSV 보안 업데이트
      ecosystem: none                   # go | python | node | helm | docker | none
      feeds: [osv]
      interval_hours: 168
    janitor: false                      # 주기적 소규모 리팩터링
    janitor_interval_hours: 168
    protected_paths: []
```

로더(`src/steward/config.py`)가 강제하는 주요 규칙: `version`은 `1`이어야 합니다. `providers[].type`은 `github`, `gitea`, `gitlab` 중 하나입니다. `auth_type`은 모든 프로바이더에서 `token`이며 `github_app`은 GitHub에서만 사용할 수 있습니다(이 경우 `app_id`, `installation_id`, `private_key`가 필요). `repos[].provider`는 구성된 프로바이더를 지정해야 하며 리포지토리 host는 그 프로바이더와 일치해야 합니다. `mode`는 `observe` 또는 `draft-pr`이며, `draft-pr`에는 `agent.sandbox: podman`과 `allow_empty_required_checks: true`가 없는 한 비어 있지 않은 `required_checks`가 필요합니다. `agent.sandbox`는 `podman` 또는 `process`입니다. `agent.api_protocol`은 위 세 값 중 하나입니다. `egress_proxy.socket_path`, `model_upstream_url`, `model_upstream_token`은 필수입니다. `storage.backend`은 `sqlite` 또는 `postgres`(후자는 `postgres_dsn` 필요)입니다. `retro.enabled`에는 `retro.target_repo`가 구성된 리포지토리의 key여야 합니다. 모든 수준에서 알 수 없는 키는 거부됩니다. `@sha256:` digest가 없는 `agent.image`와 리터럴 secret은 경고와 함께 로드됩니다.

시작 전에 검증합니다:

```bash
steward validate-config --config /etc/steward/steward.yaml
```

모든 경고를 출력한 뒤 `configuration valid: <n> provider(s), <m> repositor(y/ies)`를 출력하며, 오류가 있으면 첫 `config error`와 함께 종료 코드 1로 끝납니다.

## 검증

`steward db migrate` 이후 daemon 컨테이너 안에서 `steward doctor`를 실행합니다. Helm은 `kubectl exec deploy/steward -c steward -- steward doctor --config /etc/steward/steward.yaml`, compose는 `docker compose exec steward steward doctor --config /etc/steward/steward.yaml`입니다. 모든 검사가 통과해야만 종료 코드 0이 되며, 검사마다 한 줄을 출력합니다:

- **스키마 마이그레이션 상태** —— `database schema version <n> is current` 또는 `database schema is not migrated ...; run `steward db migrate``(검사 자체는 DDL을 실행하지 않습니다).
- **프로바이더 인증** —— 각 프로바이더 token을 플랫폼으로 검증합니다(`provider <name>: authenticated as <login>`). GitHub App 인증은 설치의 bot 계정(`{slug}[bot]`)을 해석합니다.
- **리포지토리 프로브** —— 각 `repos[]` 항목을 프로바이더 API로 프로브합니다: 리포지토리 메타데이터, check/status/로그 읽기 능력(GitHub: `check-runs`, 커밋 상태, Actions 실행. 비공개 리포지토리에서 `check-runs`가 403이면 검사 실패), GitHub의 기본 Actions 워크플로 권한, GitLab의 보호 태그. API로 확인할 수 없는 항목은 경고로 표시됩니다.
- **고정된 worker 이미지 안의 Pi CLI 격리 플래그** —— 중첩 rootless 런타임을 통해 `podman run --rm --network=none <agent.image> pi --help`를 실행하고(처음에는 worker 이미지를 pull) 출력에 필수 플래그(`--mode`, `--no-session`, `--no-context-files`, `--no-extensions`, `--no-skills`, `--tools`)가 포함되는지 확인합니다.
- **모델 프록시 스모크 검사** —— `egress_proxy.socket_path` 옆의 전용 소켓으로 임시 egress proxy를 시작하고 프록시 token을 발급한 뒤 폐기하고 소켓을 제거합니다. `doctor`는 실제 모델 키를 업스트림으로 보내지 않습니다.
- **Retro 안내** —— `retro.enabled`가 설정된 경우, 대상 리포지토리의 required checks가 Draft 변경 요청에서 실행되어야 한다는 안내입니다.

observe 전용이고 `agent.sandbox: process`인 구성은 Podman/Pi 검사를 건너뜁니다.

## 운영

daemon은 `steward run --config /etc/steward/steward.yaml`입니다(chart와 compose 모두 이것을 시작). `steward run --once`는 폴링 한 번을 실행하고 JSON 요약을 출력합니다. 아래 명령은 모두 `--config <path>`를 받으며(`STEWARD_CONFIG`에서도 가능) `kubectl exec` 또는 `docker compose exec`로 컨테이너 안에서 실행합니다.

```bash
steward ticket list --config /etc/steward/steward.yaml        # work key, kind, status, attempt, reset generation
steward scan --once --kind issue --config /etc/steward/steward.yaml   # 읽기 전용: 후속 작업을 나열하며 프로바이더에 쓰지 않음
```

- `steward ticket list`는 모든 티켓의 상태(`needs_human`, `superseded`, `waiting_ci` 등), attempt와 reset generation, 의존성 리뷰 티켓의 판정을 보여줍니다.
- `steward scan [--once] [--kind issue|reply|ci-fix|ready|review|dep-review|janitor|security|retro]`은 구성된 프로바이더를 읽어 후속 작업 항목의 JSON 목록과 오류를 출력합니다. 플랫폼이나 티켓 저장소에 아무것도 쓰지 않습니다.
- 중단된 작업은 운영자의 명시적 초기화가 필요합니다: `steward ticket reset --work-key <key> --config ...`(라이브 브랜치 head가 마지막으로 공개한 head와 다르면 `--adopt-head <sha>` 추가, 닫혔지만 병합되지 않은 변경 요청 이후에 다시 구현하려면 `--reopen-closed-cr` 추가), 그리고 사람의 push를 기록하는 `steward ticket adopt-head --repo <repo_key> --cr <n> --sha <sha> --config ...`. [배포 런북](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md)에 정확한 규칙이 있습니다(먼저 `steward:needs-human`/`steward:skip`을 제거해야 하며, 활성 티켓은 초기화할 수 없고, 병합된 변경 요청은 다시 열지 않습니다).
- Retro 메모리는 권위가 아닌 데이터입니다: `steward memory list --pending`, `steward memory approve --id <id>`, `steward memory reject --id <id>`, `steward memory search <query>`, `steward memory export --dir <dir>`. 승인된 항목만 프롬프트에 주입됩니다. `steward retro --once`는 retro 주기를 한 번 실행합니다. [retro 런북](https://github.com/omagents/steward/blob/main/docs/runbooks/retro-and-evolution.md)에 검토 흐름이 있습니다.
- `steward run --once`, `steward retro --once`, `steward db migrate`는 daemon의 단일 쓰기 잠금(`state_dir`의 `steward.lock`)을 획득합니다. daemon이 주기 중일 때 실행하지 마세요. 먼저 Deployment를 0으로 축소(`kubectl scale deployment/steward --replicas=0`)하거나 `docker compose stop steward`를 실행한 뒤 daemon을 복구하세요.

각 항목의 위치:

- daemon 출력은 컨테이너의 stdout/stderr로 갑니다: `kubectl logs -f deploy/steward` 또는 `docker compose logs -f steward`. 별도의 daemon 로그 파일은 없습니다.
- 영구적으로 보관되는 모든 것은 `/var/lib/steward` 볼륨에 있습니다: `server.state_dir`(SQLite 데이터베이스, 티켓, 메모리, 쓰기 잠금, egress 소켓, 리포지토리별 worker 워크스페이스와 그 작업 산출물), worker 이미지의 중첩 컨테이너 저장소. PostgreSQL 사용 시 상태 데이터베이스만 `storage.postgres_dsn`으로 이동합니다.
- 새 리포지토리는 `mode: observe`로 시작하고, 로그에서 `steward scan --once`와 전체 폴링 주기를 확인한 뒤 [파일럿 런북](https://github.com/omagents/steward/blob/main/docs/runbooks/pilot-openstor.md)에 따라 `draft-pr`로 전환합니다.

## 업그레이드와 롤백

- **Helm.** chart 버전을 고정하고 의도적으로 올립니다: `helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <new-v> -f values.yaml`(`image.tag`와 `agent.image` digest도 갱신). `db-migrate` initContainer는 시작할 때마다 실행됩니다. 롤백은 `helm history steward`와 `helm rollback steward <revision>`으로 합니다. 상태를 잃지 않고 중지하려면 `kubectl scale deployment/steward --replicas=0`(PVC는 유지됩니다).
- **docker compose.** `image:`를 새 digest 고정 릴리스로 바꾸고 `docker compose up -d`를 실행한 뒤 `docker compose exec steward steward db migrate --config /etc/steward/steward.yaml`를 실행합니다. 롤백은 이전 이미지 digest로 되돌리고 `docker compose up -d`를 다시 실행합니다. `docker compose stop steward`는 daemon을 중지하고 `steward-data` 볼륨을 유지합니다.
- **worker 이미지.** `agent.image`는 새 digest 또는 이전 digest를 가리키도록 바꾸고 daemon을 재시작하여 독립적으로 업그레이드/롤백합니다. daemon이 처음 사용할 때 중첩 저장소로 pull합니다.
- **긴급 중지.** 모든 리포지토리를 `mode: observe`로 바꾸고 재시작하거나, 리포지토리를 `repos`에서 제거합니다. Issue나 변경 요청에 `steward:skip` 또는 `steward:needs-human` 라벨을 붙이면 해당 작업이 중지됩니다. token 교체는 chart의 `secrets`/`existingSecret` 또는 compose의 `.env`를 갱신하고 재시작하는 것을 의미합니다.

## 문제 해결

- **중첩 Podman이 `/proc` 또는 `/sys`를 마운트할 때 `operation not permitted`로 실패합니다.** daemon 컨테이너가 중첩 런타임에 충분히 특권이 없습니다. 커널은 daemon 컨테이너 자체의 `/proc`와 `/sys`가 완전히 보일 때만 rootless Podman이 새 procfs/sysfs를 마운트하도록 허용합니다. chart의 `securityProfile: privileged`(`privileged: true`, `allowPrivilegeEscalation: true`, `SYS_ADMIN`)와 compose 파일의 `privileged: true`를 유지하세요. `securityProfile: restricted`는 마스크된/읽기 전용 `/proc` 경로가 없는 런타임에서만 대안이 됩니다. 이 상태에서 `doctor`는 Pi CLI 검사에서 fail closed 합니다.
- **worker 이미지를 pull할 수 없습니다(`doctor`가 `could not run 'pi --help' inside the pinned image`을 보고하거나 중첩 pull이 거부됨).** daemon에는 `ghcr.io`로의 이그레스가 필요하고, `ghcr.io/omagents/steward` 패키지는 pull하는 쪽에서 읽을 수 있어야 합니다. 비공개 패키지는 익명으로 pull할 수 없습니다. 패키지를 공개하거나(또는 `/var/lib/steward` 볼륨에 이미지를 미리 채워 두거나), daemon pod 자체의 이미지에 대해서는 chart에서 `image.pullSecrets`를 구성하세요. `kubectl exec deploy/steward -c steward -- podman pull <agent.image>`로 확인할 수 있습니다.
- **다른 호스트에서 GitLab의 `/-/readiness` 또는 `/-/health`가 403을 반환합니다.** GitLab은 기본적으로 readiness/health 엔드포인트를 `127.0.0.0/8`로 제한합니다. 다른 주소에서의 프로브는 `gitlab.rb`의 `gitlab_rails['monitoring_whitelist']`로 허용해야 합니다. 이는 사용자 자신의 GitLab 모니터링에 영향을 주는 것이며 Steward의 API 호출(token을 사용하는 `/api/v4`)에는 영향을 주지 않습니다.
- **`doctor` 또는 `scan`이 `database schema is not migrated ... run `steward db migrate``을 출력합니다.** 스키마가 뒤처진 것입니다. chart에서는 `db-migrate` initContainer가 시작할 때마다 마이그레이션을 적용합니다(`kubectl logs <pod> -c db-migrate` 확인). compose에서는 `docker compose exec steward steward db migrate --config /etc/steward/steward.yaml`를 실행하고, daemon이 주기 중이어서 잠금 오류가 나면 다시 시도하세요. `doctor`와 `scan`은 스스로 마이그레이션하지 않습니다.
- **push 직후 GitLab 변경 요청의 diff나 파이프라인이 없습니다.** GitLab은 MR diff와 head 파이프라인 연결을 비동기(Sidekiq)로 계산합니다. diff 엔드포인트가 잠시 500을 반환하거나 항목이 없을 수 있고, `head_pipeline`이 잠시 비어 있을 수 있습니다. 제한된 대기 후 재시도하는 것이 정상입니다. Steward는 접힌 diff나 너무 큰 diff에 대해 추측하지 않고 fail closed 합니다.
- **`steward run --once`, `steward retro --once`, `steward db migrate`가 `lock error`를 출력합니다.** 다른 프로세스가 단일 쓰기 잠금을 보유하고 있습니다. daemon을 중지하고(`kubectl scale deployment/steward --replicas=0` 또는 `docker compose stop steward`) 명령을 실행한 뒤 daemon을 복구하세요.
- **시작 시 `config error`.** 로더는 알 수 없는 키, 루프백이 아닌 비-HTTPS URL, URL에 포함된 자격 증명, 변수가 설정되지 않은 `env:NAME` 참조, `agent.sandbox: podman`이 없거나 `required_checks`가 없는 `draft-pr` 리포지토리를 거부합니다. 정확한 메시지는 `steward validate-config --config /etc/steward/steward.yaml`로 확인하세요.

## 의존성 업데이트 호환성 리뷰

Steward는 Dependabot, Renovate 같은 bot 계정이 연 의존성 업그레이드 변경 요청을 리뷰할 수 있습니다. 이 기능은 옵트인이며 기본적으로 비활성화되어 있습니다. 리포지토리에서 활성화하면 Steward는 작성자가 설정된 bot 목록에 포함되고, 열려 있으며 병합되지 않았고 fork가 아닌 변경 요청을 선택해, 의존성 manifest와 lockfile만 변경하는 변경 요청에 대해 증거 기반의 `compatible` / `incompatible` / `unverifiable` 판정을 내립니다. 증거는 결정론적입니다. 즉 daemon이 수행하는 정렬 그룹과 engines / peer 의존성 제약 검사, 그리고 manifest와 lockfile diff입니다. 릴리스 노트는 증거로 사용하지 않습니다.

설정 키:

- `dependency_bots` —— bot 작성자 목록을 최상위에 한 번만 선언하고 각 리포지토리가 이름으로 참조합니다. bot 로그인 이름은 플랫폼마다 다르므로 각 별칭은 프로바이더 **유형**(`github`, `gitea`, `gitlab`)별로 구분합니다. 참조하는 리포지토리의 프로바이더 유형에 대한 목록이 없는 별칭은 설정 로드 시 실패하며, 어느 리포지토리도 참조하지 않는 별칭은 잘못된 설정으로 거부됩니다.
- `dependency_review.enabled` —— 기본값은 `false`입니다. 활성화하려면 같은 리포지토리에 `review: true`가 필요합니다.
- `dependency_review.authors` —— `dependency_bots`의 별칭 또는 단일 리포지토리 배포를 위한 비어 있지 않은 bot 로그인 인라인 목록.
- `dependency_review.post_comment` —— 기본값은 `false`이며 판정은 로컬 ticket에만 저장됩니다. `true`로 설정하면 판정이 리뷰 댓글 하나로 게시됩니다.
- `dependency_review.groups` —— 정렬 및 제약 규칙입니다. 각 그룹은 `name`(리포지토리 내 고유), `packages`(정확한 패키지 식별자, 글롭 불가), `require_aligned: true`(모든 패키지가 변경된 manifest 전체에서 하나의 버전으로 해결되어야 함), 그리고 선택적인 `engines`(engine 키 → 같은 그룹의 패키지) 매핑으로 구성됩니다.
- `dependency_review.max_manifest_paths`(기본값 `20`)와 `dependency_review.max_manifest_bytes`(기본값 `1048576`) —— 변경된 manifest 경로가 이 수를 넘으면 분류를 거부하고, manifest가 이 바이트 수를 넘으면 읽기를 거부합니다.

판정은 참고용이며 변경 요청을 approve하거나 merge하지 않습니다. Steward는 lockfile을 직접 작성하지 않으며 lockfile은 변경 요청에 포함되어 들어옵니다. bot 목록은 `allowed_authors`와 별개입니다. `allowed_authors`는 임의의 diff에 대한 일반 리뷰를 권한을 부여하므로 bot 계정을 `allowed_authors`에 추가하지 마세요. 의존성 리뷰는 label을 추가하거나 제거하지 않으며, fork와 bot이 아닌 작성자의 변경 요청은 이 경로로 리뷰되지 않습니다.

## 상태 보고 출력 대상

Steward는 전용 상태 리포지토리에서 운영자용 상태 이슈를 최신으로 유지할 수 있습니다. 보고는 단방향 출력입니다. Steward는 개요 이슈 하나를 다시 쓰고 사람이 필요한 항목마다 추적 이슈 하나를 생성하며, 댓글이나 명령을 다시 읽지 않습니다.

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

- `status_reports` 별칭은 provider **이름**으로 지정합니다(provider 유형으로 지정하는 `dependency_bots`와 다릅니다). 모든 별칭은 최소 하나의 리포지토리에서 참조되어야 하며, 참조되지 않는 별칭은 로드 시 거부됩니다.
- 상태 리포지토리는 허용 목록에 있는 `draft-pr` 리포지토리여야 합니다. worker 안전 요구사항(`required_checks`, `agent.sandbox: podman`)은 적용되지 않으며 유지보수 설정(`review`, `janitor`, `security.ecosystem`, `dependency_review`)을 가질 수 없습니다.
- 열람 정책: 상태 리포지토리의 열람 범위는 보고되는 모든 리포지토리보다 좁거나 같아야 합니다. 보고서에는 리포지토리 이름, ticket 종류와 상태, 링크, 정제된 제목과 사유가 포함되며 비밀 정보는 없습니다.
- 동작: 개요 다시 쓰기는 보고할 상태가 바뀐 경우에만 일어나며 `min_interval_seconds`마다 최대 한 번입니다. 추적 이슈 제목은 `[needs human] ...`이며 항목이 더 이상 사람의 처리를 필요로 하지 않으면 닫히고, 사람이 닫은 뒤에는 다시 열리지 않습니다. `steward status [--alias <name>] [--json]`은 보고서를 읽기 전용으로 렌더링하고, `steward doctor`는 각 별칭과 개요 이슈 상태를 나열합니다.
- 선택적 채팅 webhook: `status_reports.<alias>.webhook`은 상태 변경(`overview`, `track_open`, `track_close`)마다 Slack 호환(기본 `format: slack`) 또는 일반 JSON 엔드포인트로 메시지 하나를 게시합니다. 이벤트는 최대 한 번만 전달되며 사람이 닫은 issue에는 전송되지 않습니다. 페이로드에는 저장소 키, 개수, 링크, 종료 사유만 포함되며 issue 제목이나 ticket 사유는 포함되지 않습니다. URL은 비밀로 취급하며(`env:`/`file:` 권장, 비-loopback은 HTTPS, 리다이렉트 미추적, 10초 타임아웃), daemon만이 호출합니다. 열람 정책은 채팅 채널에도 적용됩니다.

## 문서와 리포지토리

- [Steward 리포지토리](https://github.com/omagents/steward)
- [README 및 최소 구성](https://github.com/omagents/steward/blob/main/README.ko.md)
- [설계 사양](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [구현 계획](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [배포 런북](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) 및 [리포지토리 온보딩 체크리스트](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [openstor 파일럿 go/no-go 체크리스트](https://github.com/omagents/steward/blob/main/docs/runbooks/pilot-openstor.md) 및 [프로바이더 라이브 E2E 런북](https://github.com/omagents/steward/blob/main/docs/runbooks/provider-e2e.md)
- [기여 가이드](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) 및 [보안 정책](https://github.com/omagents/steward/blob/main/SECURITY.md)
