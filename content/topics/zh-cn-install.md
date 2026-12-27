+++
title = "安装"
description = "为 OpenCode、Codex、DeepSeek Harness 或 Pi 选择软件包，使用宿主安装器安装，并确认运行时要求。"
+++

## 宿主安装器

请选择与你的宿主对应的软件包。安装器不接受宿主位置参数。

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

安装后重启宿主。`@omagents/core` 会作为依赖自动安装；**不要将它作为 plugin 单独安装**。当前发布候选版本将五个软件包统一为 **0.27.0**。

## 运行时要求

Python 驱动的 skills 要求 PATH 中可使用 Python 3.11+（参见 [Python 环境](/topics/zh-cn-python-environments/)）。DSH 要求 Node.js `^24.22.3 || >=26.13.1` 和 DSH `>=0.3.0-rc.4 <0.3.1-0`。Pi 要求 Pi `>=1.10.0 <2`。不再有按 profile 运行的 Board Service 或独立 Board 运行时：OpenCode 和 DSH 使用进程内 Board，Pi 在宿主进程内写入各 parent Session 的事件。

可在 [宿主与支持矩阵](/topics/zh-cn-hosts/) 中对比各宿主的集成边界，并在 [更新与配置](/topics/zh-cn-updating/) 中查看各宿主的升级规则。
