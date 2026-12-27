+++
title = "코드 인텔리전스와 LSP"
description = "진단, 탐색, hover, 심볼, 미리보기 우선 편집, Linux 전용 안전 변경을 제공하는 공유 LSP 엔진."
+++

## 코드 인텔리전스와 LSP

하나의 공유 Core LSP 엔진이 모든 호스트를 지원합니다. OpenCode, DSH, Pi에서는 네이티브 `lsp` 도구이고 Codex에서는 `mcp__lsp__lsp`입니다. `diagnostics`, `definition`, `type_definition`, `implementation`, `references`, `hover`, `symbols`, `status`, `capabilities`, `reload`와 함께 미리보기 우선 편집 동작 `format`, `rename`, `rename_file`, `code_actions` 및 지속적인 `recovery` 검사를 제공합니다. 요청은 principal, root, grant를 절대 포함하지 않습니다. 권한은 호스트 세션에서 나옵니다.

서버는 `~/.omagents/lsp.json`(사용자) 또는 `<project>/.omagents/lsp.json`(신뢰된 프로젝트 전용, 승인된 명령 필요)에서 읽습니다. 검증된 TypeScript 6.0.x와 7.1.x 레이아웃은 자동으로 감지됩니다. 언어 서버는 항상 사용자가 설치하며 절대 자동 다운로드하지 않습니다. 서버가 해석되지 않는 작업 공간에는 도구도 프로세스도 생성되지 않습니다. 읽기는 작업 공간 내에서 권한이 부여되고 정산 시 다시 해시되므로 오래된 답변은 지어내지 않고 stale로 보고됩니다.

모든 쓰기 동작은 apply token이 포함된 미리보기를 반환합니다. 적용에는 해당 정확한 미리보기에 바인딩된 호스트 발급 grant와 호스트가 증명한 secure mutation capability가 추가로 필요합니다. 둘 다 없으면 apply, rollback, recovery는 작업 공간을 건드리지 않고 `unsupported`를 반환하며 경로 기반 폴백이 없습니다.

등록, `status`, `capabilities`는 서버가 해석되는 곳이면 어디서나 사용할 수 있습니다. 작업 공간 문서를 읽거나 다시 해시해야 하는 동작인 탐색, hover, 심볼, 진단 검증, reload 동기화, 모든 편집 미리보기와 적용은 descriptor 상대 안전 읽기가 필요하며, JavaScript 엔진은 Linux(`/proc/self/fd`)에서만 이를 제공합니다. macOS와 Windows에서는 경로명 검사로 폴백하지 않고 `unsupported`를 반환합니다. 편집 적용에는 Linux 전용 secure mutation 기본 요소와 대역 외 grant가 추가로 필요합니다. Codex는 plugin cache에 복사된 stdio MCP 서버를 통해 같은 엔진에 접근하며, 하나의 stdio 연결이 세션 역할과 정규 작업 공간 루트를 가진 정확히 하나의 세션에만 서비스함을 호스트가 명시적으로 증명할 때만 도구를 노출합니다. 기본 설치 프로그램은 그런 증거를 제공하지 않으므로 Codex는 호스트가 제공할 때까지 fail-closed 상태를 유지합니다.
