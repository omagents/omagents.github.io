+++
title = "Steward"
description = "GitHub, Gitea, GitLab을 위한 자체 호스팅 멀티 리포지토리 유지보수 에이전트. 샌드박스 Pi worker, Draft 변경 요청, fail-closed 게시 검증을 제공합니다."
+++

## 개요

[Steward](https://github.com/omagents/steward)는 자체 호스팅 단일 머신용 GitHub / Gitea / GitLab 멀티 리포지토리 유지보수 에이전트입니다. 프로바이더 URL, 유형, token, 명시적 리포지토리 허용 목록을 구성하면 Issue 구현, Issue 응답 / triage(`steward:reply`), 횟수 제한이 있는 플랫폼 CI 수정, Ready for review 전환, 신뢰할 수 있는 PR/MR 리뷰, 보안 업데이트, 주기적 janitor 정리, 검토된 retro 제안을 처리합니다.

**프로젝트 상태:** 구현된 MVP · 미공개. MVP 런타임, CLI, 오프라인 테스트가 구현되었지만 아직 미공개이며 pilot은 완료되지 않았습니다. 프로덕션 draft-pr 쓰기에는 real-Podman, 적대적 수용 검사, openstor go/no-go 체크리스트가 필요합니다.

## 안전 모델

- **플랫폼 CI는 외부에 유지됩니다.** Steward는 리포지토리 CI를 통합하거나 실행하지 않습니다. `steward/` 브랜치를 push하고 Draft 변경 요청을 생성하며, 프로바이더 API를 통해 check/pipeline 결과와 사용 가능한 실패 로그만 읽습니다. MVP에서는 Gitea 실패 로그를 사용할 수 없으므로 관련 수정은 추측하지 않고 사람의 검토를 위해 중지됩니다.
- **신뢰할 수 없는 worker, 신뢰할 수 있는 Publisher.** Pi worker는 `--network=none` Podman 샌드박스에서 실행되며 SCM token, daemon 비밀 정보, 실제 모델 키가 없습니다. daemon 측 egress proxy가 업스트림 자격 증명을 보유하고 단기·역할 제한 프록시 token을 발급합니다.
- **fail-closed 게시 검증.** 모든 push, ready 전환, review, reply, label 변경은 최신 권한 부여, head, diff, 정제, quick-action/chat-ops 검증을 다시 수행합니다. 불확실한 상태에서는 추측하지 않고 자동화를 중지합니다.
- **Draft만, 병합은 사람이.** Steward는 approve나 merge를 하지 않습니다. Retro 메모리는 사람이 승인할 때까지 보류되며, retro 변경은 prompts/docs 제안과 보류 메모리로 제한됩니다.

## 운영 모델

Steward는 기본적으로 API만 사용하는 `observe` 모드이며 프로바이더, Git, label, comment, review 쓰기를 수행하지 않습니다. 리포지토리를 관찰하고 플랫폼 CI, 브랜치/태그 보호, 프로바이더 자격 증명을 확인한 뒤 `draft-pr`로 전환합니다. 프로덕션 `draft-pr` 쓰기는 배포 컨테이너 이미지, 중첩 rootless Podman, digest로 고정한 worker 이미지가 필요합니다. `process` 샌드박스 모드는 단위 테스트와 모든 리포지토리 observe 구성 전용입니다.

배포 런북은 Helm chart와 docker compose 배포, 구성, `doctor` 검사, PostgreSQL 옵션, 롤백을 다룹니다. 온보딩 체크리스트는 프로바이더 token, label, required checks, 사람 승인이 필요한 배포 job, CI 권한 요구 사항을 다룹니다.

## 배포

Steward는 **하나의 컨테이너 이미지** `ghcr.io/omagents/steward`로 배포되며, 신뢰할 수 있는 daemon(Python 3.12 + steward + rootless Podman + Git, uid 10001)과 신뢰할 수 없는 worker(Node + Pi + Git + `socat` + egress forwarder, 이미지의 기본 entrypoint) 역할을 모두 담당합니다. daemon은 자체 컨테이너 안에서 실행되고, **daemon 컨테이너 안에 중첩된 rootless Podman**으로 worker를 시작합니다(설계 사양 옵션 B). 배포 방법은 Helm chart 또는 docker compose뿐이며, systemd unit은 없고 `pip install`은 개발자 워크플로일 뿐 배포 방법이 아닙니다.

**이미지 태그:** `main`에 push할 때마다 `ghcr.io/omagents/steward:canary`가 공개됩니다. 릴리스(git tag `v*`)에서는 `ghcr.io/omagents/steward:<version>`과 `:latest`, 그리고 chart `ghcr.io/omagents/charts/steward:<version>`이 공개됩니다. chart는 릴리스 시에만 빌드됩니다. 프로덕션에서는 `agent.image`(worker 이미지, daemon과 동일한 아티팩트)를 digest로 고정합니다: `ghcr.io/omagents/steward@sha256:...`.

### Helm chart

```bash
helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <v> -f values.yaml
kubectl logs -f deploy/steward
```

최소 `values.yaml`(기본값은 `charts/steward/values.yaml`):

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

compose 파일은 `./steward.yaml`을 `/etc/steward/steward.yaml`에 읽기 전용으로 마운트하고, `.env`에서 secret을 읽어(`env:NAME` 참조용) 상태를 `steward-data` 볼륨의 `/var/lib/steward`에 저장합니다. 프로덕션에서는 이미지를 digest로 고정하세요.

### 보안 컨텍스트(옵션 B)

중첩 rootless Podman은 `/proc`가 완전히 보이는 환경에서 중첩 컨테이너를 실행할 수 있도록 daemon 컨테이너를 `privileged: true`로 실행합니다. daemon 프로세스는 uid/gid 10001로 실행되며, worker 컨테이너는 별도 네임스페이스에서 `--network=none` 및 SCM/daemon 자격 증명 없이 실행됩니다. chart와 Compose는 이 privileged 기본값을 사용하며, 이 패키징에도 프로덕션 수용 검사와 openstor pilot 게이트가 필요합니다.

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

## 문서와 리포지토리

- [Steward 리포지토리](https://github.com/omagents/steward)
- [README 및 최소 구성](https://github.com/omagents/steward/blob/main/README.ko.md)
- [설계 사양](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [구현 계획](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [배포 런북](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) 및 [리포지토리 온보딩 체크리스트](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [기여 가이드](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) 및 [보안 정책](https://github.com/omagents/steward/blob/main/SECURITY.md)
