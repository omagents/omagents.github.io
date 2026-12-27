+++
title = "설치"
description = "OpenCode, Codex, DeepSeek Harness, Pi용 패키지를 선택하고 호스트 설치 프로그램으로 설치하며 런타임 요구 사항을 확인합니다."
+++

## 호스트 설치 프로그램

사용하는 호스트에 맞는 패키지를 선택하세요. 설치 프로그램에는 호스트 위치 인자가 없습니다.

```bash
# OpenCode
npx @omagents/omagents

# Codex
npx @omagents/omagents-codex

# DeepSeek Harness
dsh plugin --profile web add @omagents/omagents-dsh

# Pi
npx @omagents/omagents-pi
```

설치 후 호스트를 다시 시작하세요. `@omagents/core`는 의존성으로 자동 설치되므로 **plugin으로 별도 설치하지 마세요**. 현재 릴리스 후보는 다섯 패키지 모두 **0.27.0**로 정렬되어 있습니다.

## 런타임 요구 사항

Python 기반 skills를 사용하려면 PATH에서 Python 3.11+를 사용할 수 있어야 합니다([Python 환경](/topics/ko-python-environments/) 참조). DSH에는 Node.js `^24.22.3 || >=26.13.1` 및 DSH `>=0.3.0-rc.4 <0.3.1-0`이 필요합니다. Pi에는 Pi `>=1.10.0 <2`가 필요합니다. 프로필별 Board Service나 별도 Board 런타임은 없습니다. OpenCode와 DSH는 프로세스 내 Board를 사용하고 Pi는 호스트 프로세스에서 각 parent Session의 이벤트를 기록합니다.

통합 표면 비교는 [호스트 및 지원 매트릭스](/topics/ko-hosts/)에서, 호스트별 업그레이드 규칙은 [업데이트 및 구성](/topics/ko-updating/)에서 확인하세요.
