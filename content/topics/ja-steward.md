+++
title = "Steward"
description = "GitHub、Gitea、GitLab 向けのセルフホスト型マルチリポジトリ保守エージェント。サンドボックス化された Pi worker、Draft 変更リクエスト、fail-closed 公開検証を備えます。"
+++

## 概要

[Steward](https://github.com/omagents/steward) は、セルフホストの単一マシン向け GitHub / Gitea / GitLab マルチリポジトリ保守エージェントです。プロバイダーの URL、種類、token、明示的なリポジトリ許可リストを設定すると、Issue の実装、Issue 返信 / triage（`steward:reply`）、上限付きのプラットフォーム CI 修正、Ready for review への移行、信頼できる PR/MR レビュー、セキュリティ更新、定期的な janitor クリーンアップ、レビュー済みの retro 提案を処理します。

**プロジェクト状態：** 実装済み MVP · 未公開。MVP ランタイム、CLI、オフライン tests は実装済みですが、未公開かつ pilot 未完了です。本番 draft-pr 書き込みには real-Podman、敵対的受入れ検査、openstor go/no-go チェックリストが必要です。

## 安全モデル

- **プラットフォーム CI は外部のまま。** Steward はリポジトリ CI を統合も実行もせず、`steward/` ブランチの push、Draft 変更リクエストの作成、プロバイダー API からの check/pipeline 結果と利用可能な失敗ログの読み取りのみを行います。MVP では Gitea の失敗ログを取得できないため、該当する修復は推測せず人間のレビューで停止します。
- **不可信な worker、信頼できる Publisher。** Pi worker は `--network=none` の Podman サンドボックスで動作し、SCM token、daemon の秘密情報、実際のモデルキーを持ちません。daemon 側の egress proxy が上流資格情報を保持し、短期間・ロール限定のプロキシ token を発行します。
- **fail-closed な公開検証。** push、ready 移行、review、reply、label 変更のたびに、認可、head、diff、サニタイズ、quick-action/chat-ops 検証を新たに実行します。不確実な場合は推測せず自動化を停止します。
- **Draft のみ、マージは人間。** Steward は approve も merge も行いません。Retro メモリは人間が承認するまで保留され、retro の変更は prompts/docs 提案と保留メモリに限定されます。

## 運用モデル

Steward はデフォルトで API のみを使う `observe` モードになり、プロバイダー、Git、label、comment、review への書き込みを行いません。リポジトリを観察し、プラットフォーム CI、ブランチ/タグ保護、プロバイダー資格情報を確認してから `draft-pr` に移行します。本番の `draft-pr` 書き込みには Linux、Podman、固定ダイジェストの worker イメージが必要です。`process` サンドボックスモードは単体テストと全リポジトリ observe 構成専用です。

デプロイ手順では systemd サービス、設定、`doctor` チェック、PostgreSQL オプション、ロールバックを扱います。導入チェックリストではプロバイダー token、label、required checks、人間承認が必要なデプロイ job、CI 権限要件を扱います。

## ドキュメントとリポジトリ

- [Steward リポジトリ](https://github.com/omagents/steward)
- [README と最小構成](https://github.com/omagents/steward/blob/main/README.ja.md)
- [設計仕様](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [実装計画](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [デプロイ手順](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) と [リポジトリ導入チェックリスト](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [コントリビューションガイド](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) と [セキュリティポリシー](https://github.com/omagents/steward/blob/main/SECURITY.md)
