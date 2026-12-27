+++
title = "ホストとサポートマトリクス"
description = "OpenCode、Codex、DeepSeek Harness、Pi の統合サーフェス、導入される機能、復旧動作を比較します。"
+++

## サポートマトリクス

| ホストまたは役割                           | パッケージ                 | インストール                                          | Skills                               | バックグラウンド実行と復旧                                                                                                              | 管理サーフェス                                                                    |
| :----------------------------------------- | :------------------------- | :---------------------------------------------------- | :----------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------- |
| **OpenCode 1.xおよびOpenCode 2.x**         | `@omagents/omagents`       | `npx @omagents/omagents`                              | **31**：OmAgents 16 + Superpowers 15 | V1は`task(background: true)`、V2は常にバックグラウンドで実行されるネイティブ`subagent(...)`を使用。プロセス内Core Job Board、完了配信、復旧。 | `/ps`、`parallel_status`、`cancel_task`、親コンテキストへの結果、OpenCode TUI状態 |
| **Codex**                                  | `@omagents/omagents-codex` | `npx @omagents/omagents-codex`                        | **31**：OmAgents 16 + Superpowers 15 | Codexネイティブsubagents。OpenCode並列エンジンとDSH Web Job Boardはインストールされません。                                             | Codexネイティブインターフェースとskills                                           |
| **DeepSeek Harness (DSH)**                 | `@omagents/omagents-dsh`   | `dsh plugin --profile web add @omagents/omagents-dsh` | **31**：OmAgents 16 + Superpowers 15 | ネイティブ非同期`subagent`ライフサイクル、プロセス内Board、キャンセル、復旧、`/ps`、`parallel_status`、`cancel_task`               | 認可されたRemote `watchJobs`ストリームとネイティブReact Web Job Board             |
| **Pi**                                     | `@omagents/omagents-pi`    | `npx @omagents/omagents-pi`                           | **31**：OmAgents 16 + Superpowers 15 | Session-local Core Job Boardを使う実際のバックグラウンド`pi`子session。`sessions/<parentSessionId>/board.jsonl`に永続化し、キャンセルと再起動復旧に対応                   | `/ps`、`parallel_status`、`cancel_task`、親コンテキストへの結果                   |
| **共有ライブラリ（ホストpluginではない）** | `@omagents/core`           | 自動依存関係。ユーザーによる個別インストール不要      | 共有skill定義とSuperpowersアセット   | ホスト非依存の実行状態、永続化、MCP解決、researchアセット、Python環境                                                                   | スタンドアロンUIなし                                                              |

各ホストパッケージは、揃ったバージョンのCoreだけに依存し、他のホストパッケージには依存しません。

**OpenCode 1.xは凍結されています。** 上流は公開を停止し（最終リリース`v1.19.6`、2026-11-17）、そのインストーラーはV1プラグインを読み込めないOpenCode 2へのアップグレードを案内します。OmAgentsは1.x利用者が動作し続けるために二重エントリーポイントを維持するだけで、V1専用機能は追加せず、**2027-05-01**以降の最初のリリースでこのサポートを削除します。
