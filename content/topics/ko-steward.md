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

Steward는 기본적으로 API만 사용하는 `observe` 모드이며 프로바이더, Git, label, comment, review 쓰기를 수행하지 않습니다. 리포지토리를 관찰하고 플랫폼 CI, 브랜치/태그 보호, 프로바이더 자격 증명을 확인한 뒤 `draft-pr`로 전환합니다. 프로덕션 `draft-pr` 쓰기는 Linux, Podman, 고정 다이제스트 worker 이미지가 필요합니다. `process` 샌드박스 모드는 단위 테스트와 모든 리포지토리 observe 구성 전용입니다.

배포 런북은 systemd 서비스, 구성, `doctor` 검사, PostgreSQL 옵션, 롤백을 다룹니다. 온보딩 체크리스트는 프로바이더 token, label, required checks, 사람 승인이 필요한 배포 job, CI 권한 요구 사항을 다룹니다.

## 문서와 리포지토리

- [Steward 리포지토리](https://github.com/omagents/steward)
- [README 및 최소 구성](https://github.com/omagents/steward/blob/main/README.ko.md)
- [설계 사양](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [구현 계획](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [배포 런북](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) 및 [리포지토리 온보딩 체크리스트](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [기여 가이드](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) 및 [보안 정책](https://github.com/omagents/steward/blob/main/SECURITY.md)
