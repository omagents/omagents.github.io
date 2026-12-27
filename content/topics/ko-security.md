+++
title = "보안 및 신뢰 경계"
description = "보고 정책, 호스트 신뢰 경계, 범위 지정 권한 부여, fail-closed 신뢰된 읽기, 플랫폼·자식 환경·자격 증명 규칙."
+++

## 지원 버전 및 보고

지원되는 릴리스 라인과 공개 절차는 [SECURITY.md](https://github.com/omagents/omagents/blob/main/SECURITY.md)에 유지됩니다. 취약점에 대해 공개 GitHub issue를 열지 마세요. GitHub Security Advisories 또는 [security@omagents.dev](mailto:security@omagents.dev)를 통해 설명, 재현 단계, 영향받는 버전, 영향, 제안 수정을 비공개로 보고하세요.

## 신뢰 경계와 권한 부여

OmAgents는 호스트 네이티브 도구를 확장하고 권한을 호스트 세션에 고정합니다. Board 상태는 profile 전역 작성자가 아니라 호스트 프로세스 또는 parent Session에 범위가 지정됩니다. 모든 `read_artifact` 호출은 job 범위를 다시 확인하고 바이트 오프셋에서 최대 64 KiB를 반환하며, 없는 ID와 범위 밖 ID를 같은 not-found로 처리합니다. 타입이 지정된 결과는 내용 해시를 사용하며 레거시 결과 요약이 타입이 지정된 결과 필드를 덮어쓰지 않습니다.

사용자 정의 MCP 구성과 우선순위가 더 높은 사용자 또는 신뢰된 프로젝트 skills가 내장 등록보다 우선합니다. 프로젝트 LSP 구성과 명령은 입증된 프로젝트 신뢰와 승인된 명령이 필요합니다. 쓰기 동작은 정확한 미리보기에 바인딩된 호스트 발급 grant와 호스트가 증명한 secure mutation capability가 있을 때만 적용됩니다. 기본 Pi와 DSH 호스트는 그 capability를 제공하지 않으므로 편집은 미리보기 전용으로 유지됩니다. Codex LSP는 호스트가 stdio 연결당 하나의 세션임을 증명할 때까지 fail-closed 상태를 유지합니다.

## 플랫폼 및 자격 증명 규칙

descriptor 상대 조상 읽기로 증거를 고정하는 신뢰된 [Deep Research](/topics/ko-deep-research/) 읽기와 [LSP](/topics/ko-lsp/) 보안 문서 읽기 및 변경은 Linux 전용(`/proc/self/fd`)입니다. macOS와 Windows에서는 경로명 검사로 폴백하지 않고 `unsupported`를 반환합니다. 자식 환경은 로더 및 인터프리터 주입 변수를 거부하는 허용 목록으로 구성됩니다. Codex는 설치 시 provider와 자격 증명 구성을 고정하고, 플랫폼이 지원하면 비밀이 포함된 plugin 파일을 비공개 POSIX 모드(디렉터리 `0700`, 파일 `0600`)로 저장합니다.

보안 문제는 비공개로 보고하고 책임 있는 공개 절차를 따르세요. 테스트나 감사 발견을 해결하기 위해 fail-closed 계약을 약화하지 마세요.
