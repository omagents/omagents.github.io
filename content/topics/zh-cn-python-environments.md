+++
title = "Python 环境"
description = "持久 OmAgents base 环境、按需项目 overlay、解释器漂移修复，以及自动安装与按需安装的软件包。"
+++

## Python 环境

持久 agent base 只会自动配置 `jinja2`。MarkItDown、Playwright 等可选 Python 工具仅在对应 skill 需要时**按需安装**，不属于自动设置内容。项目依赖使用按需 overlay，绝不会要求修改已有项目 `.venv`。

环境选择、跨平台路径和 CLI 用法请参阅 `agents-python-tools` skill。项目命令由 [`omagents/omagents`](https://github.com/omagents/omagents) 仓库中的 `packages/core/hooks/project-venv.js` 实现。base 和项目环境都不会被自动删除。

base 环境由具体解释器创建，而不是版本管理器的软链，因此 nix/Homebrew 升级不会悄悄把已有环境指向另一个 Python。若已经发生，下一次使用 Python 的请求会依据 `pyvenv.cfg` 就地修复解释器软链；无法修复时给出精确的重建命令，而不是只报一句 `No module named pip`。`omagents-pi-doctor` 会报告同样的漂移。Pi 同时保持启动静默：降级状态（内存 Job Board、skill 或 MCP 失败、Python 配置失败）只出现在 `omagents` 页脚状态和 `/ps` 中，不再打印到 TUI 上方。
