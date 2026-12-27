+++
title = "Python 환경"
description = "영구 OmAgents base 환경, 온디맨드 프로젝트 overlay, 인터프리터 드리프트 복구, 자동 및 온디맨드 패키지."
+++

## Python 환경

영구 agent base에서는 `jinja2`만 자동으로 provision됩니다. MarkItDown과 Playwright 같은 선택적 Python 도구는 해당 skill이 필요로 할 때 **온디맨드로 설치**되며 자동 설정에 포함되지 않습니다. 프로젝트 의존성은 온디맨드 overlay를 사용하며 기존 프로젝트 `.venv`를 수정할 필요가 없습니다.

환경 선택, 크로스 플랫폼 경로 및 CLI 지침은 `agents-python-tools` skill을 참조하세요. 프로젝트 명령은 [`omagents/omagents`](https://github.com/omagents/omagents) 저장소의 `packages/core/hooks/project-venv.js`에 구현되어 있습니다. base와 프로젝트 환경 모두 자동 삭제되지 않습니다.

base 환경은 버전 관리자 래퍼가 아니라 구체적인 interpreter로 생성되므로, nix/Homebrew 업그레이드로 기존 환경이 다른 Python을 가리키게 되지 않습니다. 이미 어긋난 경우 다음 Python 사용 요청이 `pyvenv.cfg`를 근거로 interpreter 링크를 그 자리에서 복구하며, 복구할 수 없으면 `No module named pip`만 남기지 않고 정확한 재생성 명령을 반환합니다. `omagents-pi-doctor`도 동일한 불일치를 보고합니다. Pi는 시작할 때도 아무것도 출력하지 않습니다. 저하 상태(메모리 Job Board, skill 또는 MCP 실패, Python provisioning 실패)는 `omagents` footer 칩과 `/ps`에만 나타나며 TUI 위에 줄이 출력되지 않습니다.
