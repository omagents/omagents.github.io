+++
title = "インストール"
description = "OpenCode、Codex、DeepSeek Harness、Pi に合うパッケージを選び、ホストのインストーラーでインストールし、実行要件を確認します。"
+++

## ホスト用インストーラー

使用するホストのパッケージを選択してください。インストーラーにホストの位置引数はありません。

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

インストール後にホストを再起動してください。`@omagents/core`は依存関係として自動的にインストールされるため、**pluginとして別途インストールしないでください**。現在のリリース候補では、5つのパッケージすべてが**0.27.0**に揃っています。

## 実行要件

Pythonを使用するskillsには、PATH上のPython 3.11+が必要です（[Python 環境](/topics/ja-python-environments/)を参照）。DSHにはNode.js `^24.22.3 || >=26.13.1`とDSH `>=0.3.0-rc.4 <0.3.1-0`が必要です。PiにはPi `>=1.10.0 <2`が必要です。profileごとのBoard Serviceや独立したBoardランタイムはありません。OpenCodeとDSHはプロセス内Boardを使い、Piはホストプロセス内で各parent Sessionのイベントを書き込みます。

統合サーフェスの比較は[ホストとサポートマトリクス](/topics/ja-hosts/)を、ホスト別のアップデート規則は[アップデートと設定](/topics/ja-updating/)を参照してください。
