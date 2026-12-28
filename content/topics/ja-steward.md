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

Steward はデフォルトで API のみを使う `observe` モードになり、プロバイダー、Git、label、comment、review への書き込みを行いません。リポジトリを観察し、プラットフォーム CI、ブランチ/タグ保護、プロバイダー資格情報を確認してから `draft-pr` に移行します。本番の `draft-pr` 書き込みには配布コンテナイメージ、ネストされた rootless Podman、digest で固定した worker イメージが必要です。`process` サンドボックスモードは単体テストと全リポジトリ observe 構成専用です。

デプロイ手順では Helm chart と docker compose によるデプロイ、設定、`doctor` チェック、PostgreSQL オプション、ロールバックを扱います。導入チェックリストではプロバイダー token、label、required checks、人間承認が必要なデプロイ job、CI 権限要件を扱います。

## デプロイ

Steward は**単一のコンテナイメージ** `ghcr.io/omagents/steward` として配布され、信頼できる daemon（Python 3.12 + steward + rootless Podman + Git、uid 10001）と信頼できない worker（Node + Pi + Git + `socat` + egress forwarder。イメージのデフォルト entrypoint）の 2 つの役割を担います。daemon は自身のコンテナ内で動作し、**daemon コンテナ内のネストされた rootless Podman** で worker を起動します（設計仕様のオプション B）。デプロイ方法は Helm chart または docker compose のみです。systemd unit はなく、`pip install` は開発者ワークフローでありデプロイ方法ではありません。

**イメージタグ:** `main` への push ごとに `ghcr.io/omagents/steward:canary` が公開されます。リリース（git tag `v*`）では `ghcr.io/omagents/steward:<version>` と `:latest`、および chart `ghcr.io/omagents/charts/steward:<version>` が公開されます。chart がビルドされるのはリリース時のみです。本番環境では `agent.image`（worker イメージ。daemon と同じアーティファクト）を digest で固定します: `ghcr.io/omagents/steward@sha256:...`。

### Helm chart

```bash
helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <v> -f values.yaml
kubectl logs -f deploy/steward
```

最小限の `values.yaml`（デフォルト値は `charts/steward/values.yaml`）:

```yaml
image:
  repository: ghcr.io/omagents/steward
  tag: <v>                       # release version; :canary tracks main
config: |                        # rendered verbatim into a ConfigMap at /etc/steward/steward.yaml
  version: 1
  server:
    state_dir: /var/lib/steward/state
  storage:
    backend: sqlite
    sqlite_path: /var/lib/steward/state/state.db
  providers: []
  agent:
    sandbox: podman
    image: ghcr.io/omagents/steward@sha256:<digest>   # same image as the daemon; pinned by digest
  repos: []
secrets:                         # referenced from config as env:NAME (or use existingSecret)
  STEWARD_MODEL_API_KEY: ...
persistence:
  enabled: true
  size: 10Gi
```

### docker compose

```bash
docker compose -f deploy/compose/docker-compose.yaml up -d
```

compose ファイルは `./steward.yaml` を `/etc/steward/steward.yaml` に読み取り専用でマウントし、`.env` から secret を読み込み（`env:NAME` 参照用）、状態を `steward-data` ボリュームの `/var/lib/steward` に保存します。本番環境ではイメージを digest で固定してください。

### セキュリティコンテキスト（オプション B）

ネストされた rootless Podman では、`/proc` を完全に可視化して入れ子のコンテナを実行するため、daemon コンテナを `privileged: true` で実行します。daemon プロセスは uid/gid 10001 のままで、worker コンテナは独立した名前空間で `--network=none` かつ SCM/daemon の認証情報なしで実行されます。chart と Compose はこの privileged デフォルトを使用します。この配布形態でも、本番受入れ検査と openstor pilot のゲートは必要です。

## 依存関係更新の互換性レビュー

Steward は、Dependabot や Renovate などの bot アカウントが作成した依存関係アップグレードの変更リクエストをレビューできます。この機能はオプトインで、デフォルトでは無効です。リポジトリで有効にすると、Steward は作者が設定された bot リストに含まれる、open かつ未マージ、fork でない変更リクエストを選択し、依存関係の manifest と lockfile のみを変更する変更リクエストに対して、証拠に基づく `compatible` / `incompatible` / `unverifiable` の判定を下します。証拠は決定的なもの、すなわち daemon が実行するアライメントグループと engines / peer 依存の制約チェック、そして manifest と lockfile の diff です。リリースノートは証拠としては扱いません。

設定キー:

- `dependency_bots` —— bot 作者リストを最上位で一度だけ宣言し、各リポジトリから名前で参照します。bot のログイン名はプラットフォームごとに異なるため、各エイリアスはプロバイダーの**種類**（`github`、`gitea`、`gitlab`）ごとに分けます。参照するリポジトリのプロバイダー種類に対応するリストを持たないエイリアスは設定の読み込み時に失敗し、どのリポジトリからも参照されないエイリアスは無効な設定として拒否されます。
- `dependency_review.enabled` —— デフォルトは `false` です。有効にするには同じリポジトリで `review: true` が必要です。
- `dependency_review.authors` —— `dependency_bots` のエイリアス、または単一リポジトリ向けの空でない bot ログイン名のインラインリスト。
- `dependency_review.post_comment` —— デフォルトは `false` で、判定はローカルの ticket にのみ保存されます。`true` にすると、判定が 1 件のレビューコメントとして投稿されます。
- `dependency_review.groups` —— アライメントと制約のルール。各グループは `name`（リポジトリ内で一意）、`packages`（正確なパッケージ識別子。グロブ不可）、`require_aligned: true`（すべてのパッケージが変更された manifest 全体で 1 つのバージョンに解決される必要がある）、および省略可能な `engines`（engine キー → 同じグループ内のパッケージ）で構成されます。
- `dependency_review.max_manifest_paths`（デフォルト `20`）と `dependency_review.max_manifest_bytes`（デフォルト `1048576`）—— 変更された manifest パスがこの数を超えると分類を拒否し、manifest がこのバイト数を超えると読み取りを拒否します。

判定は助言であり、変更リクエストを approve したり merge したりすることはありません。Steward は lockfile を作成せず、lockfile は変更リクエストに含まれて届きます。bot リストは `allowed_authors` とは別物です。`allowed_authors` は任意の diff の通常レビューを許可するものであり、bot アカウントを `allowed_authors` に追加しないでください。依存関係レビューは label を追加も削除もせず、fork および bot 以外の作者による変更リクエストがこのパスでレビューされることはありません。

## ドキュメントとリポジトリ

- [Steward リポジトリ](https://github.com/omagents/steward)
- [README と最小構成](https://github.com/omagents/steward/blob/main/README.ja.md)
- [設計仕様](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [実装計画](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [デプロイ手順](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) と [リポジトリ導入チェックリスト](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [コントリビューションガイド](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) と [セキュリティポリシー](https://github.com/omagents/steward/blob/main/SECURITY.md)
