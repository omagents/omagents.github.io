+++
title = "Steward"
description = "GitHub、Gitea、GitLab 向けのセルフホスト型マルチリポジトリ保守エージェント。サンドボックス化された Pi worker、Draft 変更リクエスト、fail-closed 公開検証を備えます。"
+++

## 概要

[Steward](https://github.com/omagents/steward) は、セルフホストの単一マシン向け GitHub / Gitea / GitLab マルチリポジトリ保守エージェントです。プロバイダーの URL、種類、token、明示的なリポジトリ許可リストを設定すると、Issue の実装、Issue 返信 / triage（`steward:reply`）、上限付きのプラットフォーム CI 修正、Ready for review への移行、信頼できる PR/MR レビュー、セキュリティ更新、定期的な janitor クリーンアップ、レビュー済みの retro 提案を処理します。

**プロジェクト状態：** 実装済み MVP · 公開済み。MVP ランタイム、CLI、オフライン tests は実装済みで、公開済み（v0.3.0）かつ pilot 未完了です。本番 draft-pr 書き込みには real-Podman、敵対的受入れ検査、openstor go/no-go チェックリストが必要です。本番 draft-pr 書き込みには real-Podman、敵対的受入れ検査、openstor go/no-go チェックリストが必要です。詳しくは、MVP ランタイムは本リポジトリに実装されており、push のたびに CI で検証されています。Python 3.12 と 3.13 で PostgreSQL を使ったユニット/契約テスト、配布イメージを使った実際の rootless-podman サンドボックステスト、使い捨ての Gitea 1.22.6 と GitLab CE 17.5.2 に対する実際のプロバイダー E2E、kind ベースの Helm chart E2E です。デプロイは Helm chart または docker compose のみでサポートされます（systemd unit はありません。`pip install` は開発者ワークフローです）。本番 `draft-pr` 書き込みに残された 2 つのゲートは、敵対的受入テストスイートと `docs/runbooks/pilot-openstor.md` のパイロット go/no-go チェックリストです。最新の公開リリースは `v0.3.0` です（最初のリリースは `v0.1.0`）。`:latest` はリリースに追従し、`:canary` は `main` を追跡します。

## 安全モデル

- **プラットフォーム CI は外部のまま。** Steward はリポジトリ CI を統合も実行もせず、`steward/` ブランチの push、Draft 変更リクエストの作成、プロバイダー API からの check/pipeline 結果と利用可能な失敗ログの読み取りのみを行います。MVP では Gitea の失敗ログを取得できないため、該当する修復は推測せず人間のレビューで停止します。
- **不可信な worker、信頼できる Publisher。** Pi worker は `--network=none` の Podman サンドボックスで動作し、SCM token、daemon の秘密情報、実際のモデルキーを持ちません。daemon 側の egress proxy が上流資格情報を保持し、短期間・ロール限定のプロキシ token を発行します。
- **fail-closed な公開検証。** push、ready 移行、review、reply、label 変更のたびに、認可、head、diff、サニタイズ、quick-action/chat-ops 検証を新たに実行します。不確実な場合は推測せず自動化を停止します。
- **Draft のみ、マージは人間。** Steward は approve も merge も行いません。Retro メモリは人間が承認するまで保留され、retro の変更は prompts/docs 提案と保留メモリに限定されます。

## 運用モデル

Steward はデフォルトで API のみを使う `observe` モードになり、プロバイダー、Git、label、comment、review への書き込みを行いません。リポジトリを観察し、プラットフォーム CI、ブランチ/タグ保護、プロバイダー資格情報を確認してから `draft-pr` に移行します。本番の `draft-pr` 書き込みには配布コンテナイメージ、ネストされた rootless Podman、digest で固定した worker イメージが必要です。`process` サンドボックスモードは単体テストと全リポジトリ observe 構成専用です。

このページがデプロイのチュートリアルです。インストール、設定、検証、運用、アップグレードとロールバック、トラブルシューティングの順に説明します。[デプロイ手順書](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) は同じ手順を token 権限とプラットフォーム CI の前提条件込みで扱い、[導入チェックリスト](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md) は各リポジトリのプロバイダー token、label、required checks、人間承認が必要なデプロイ job、CI 権限要件を扱います。

## インストール

Steward は**単一のコンテナイメージ** `ghcr.io/omagents/steward` として配布され、信頼できる daemon（Python 3.12 + steward + rootless Podman + Git、uid 10001）と信頼できない worker（Node + Pi + Git + `socat` + egress forwarder。イメージのデフォルト entrypoint）の 2 つの役割を担います。daemon は自身のコンテナ内で動作し、**daemon コンテナ内のネストされた rootless Podman** で worker を起動します（設計仕様のオプション B）。デプロイ方法は Helm chart または docker compose のみです。systemd unit はなく、`pip install` は開発者ワークフローでありデプロイ方法ではありません。

### 前提条件

- pod/コンテナを**特権モード（privileged）**とユーザー名前空間付きで実行できる Kubernetes クラスター（Helm）または Docker ホスト（compose）。ネストされた rootless Podman は worker ごとに新しい procfs/sysfs をマウントしますが、カーネルがそれを許可するのは daemon コンテナ自身の `/proc` と `/sys` が完全に可視な場合だけです。コンテナランタイムがデフォルトで `/proc` 配下にマウントするマスク済み/読み取り専用パスがあると、マウントは失敗します（`operation not permitted`）。そのため chart と compose ファイルは daemon コンテナを `privileged: true` で実行しますが、daemon **プロセス**自体は引き続き非特権の uid/gid 10001 で動作します。
- daemon から `ghcr.io` へのレジストリ通信。`/var/lib/steward` ボリュームを事前に用意していない限り、初回使用時に worker イメージをネストされたコンテナストレージへ pull するために必要です。
- `/var/lib/steward` 用の永続ボリューム（状態データベース、チケット、メモリ、worker ストレージ）。chart はデフォルトで 10Gi の PVC を作成し、compose は名前付きボリューム `steward-data` を使用します。
- プロバイダー token とモデル API キー。secret として提供します（`steward.yaml` では `env:NAME` 参照）。

### イメージとタグ

`ghcr.io/omagents/steward`: `:canary` は `main` を追跡し、push のたびに公開されます（最新リリース `v0.3.0` を公開済み）。リリース（git tag `v*`）では `:<version>` と `:latest`、および chart `ghcr.io/omagents/charts/steward:<version>` が公開され、chart がビルドされるのはリリース時のみです。本番環境では `agent.image`（worker イメージ。daemon と同じアーティファクト）を digest で固定します: `ghcr.io/omagents/steward@sha256:...`。daemon にも同じイメージを使います（chart の `image.tag`、compose の `image:`）。

### ワンラインインストーラー

[`deploy/install.sh`](https://github.com/omagents/steward/blob/main/deploy/install.sh) は、デフォルトで `observe` モードの Steward を起動します。このモードはプロバイダーから読み取るだけで、リポジトリに書き込むことはありません。`steward.yaml` と `docker-compose.yaml` をレンダリングし、secret を表示せずに `0600` モードで `.env` を書き込み、設定を検証してイメージを pull し、`steward db migrate` を実行し、`up -d` で daemon を起動し、`steward doctor` を実行します。再実行も安全です。

```bash
STEWARD_REPO_URL=... STEWARD_REPO_TOKEN=... STEWARD_MODEL_API_KEY=... curl -fsSL https://raw.githubusercontent.com/omagents/steward/main/deploy/install.sh | bash
```

すべては環境変数から渡します。対話入力はなく、secret も表示されません。書き込みを許可するには、必須変数に加えて `STEWARD_MODE=draft-pr STEWARD_REQUIRED_CHECKS=<check names>`（パスする必要があるプラットフォーム CI のチェック名）を指定して再実行し、pilot go/no-go チェックリストを完了してください。以下の Helm と docker compose は引き続き手動の方法です。

| 変数 | 必須 | デフォルト | 用途 |
| --- | --- | --- | --- |
| `STEWARD_REPO_URL` | はい | — | 1 つ以上のリポジトリ URL（スペース区切り）。それぞれが `repos[]` のエントリになります |
| `STEWARD_REPO_TOKEN` | はい | — | プロバイダー API token。`.env` に書き込まれ、`env:STEWARD_REPO_TOKEN` として参照されます |
| `STEWARD_MODEL_API_KEY` | はい | — | モデルアップストリームのキー。`.env` に書き込まれ、`env:STEWARD_MODEL_API_KEY` として参照されます |
| `STEWARD_REQUIRED_CHECKS` | `draft-pr` の場合は必須 | — | パスする必要があるプラットフォーム CI のチェック名（スペース区切り） |
| `STEWARD_MODE` | いいえ | `observe` | `observe` または `draft-pr` |
| `STEWARD_PROVIDER` | いいえ | `github` | `github`、`gitea`、`gitlab` |
| `STEWARD_PROVIDER_URL` | いいえ | プロバイダータイプのパブリックインスタンス（例: `https://github.com`） | プロバイダーのベース URL。Gitea のデフォルトはプレースホルダー `https://gitea.example.com` のため、明示的に設定してください |
| `STEWARD_IMAGE` | いいえ | `ghcr.io/omagents/steward:canary` | daemon とその worker の両方で使われる配布イメージ |
| `STEWARD_INSTALL_DIR` | いいえ | `./steward` | `steward.yaml`、`docker-compose.yaml`、`.env` が置かれるディレクトリ |
| `STEWARD_NO_START` | いいえ | 未設定 | `1` でファイルをレンダリングして終了し、docker コマンドは一切実行しません |
| `STEWARD_MODEL_UPSTREAM_URL` | いいえ | `https://api.openai.com` | `egress_proxy.model_upstream_url` |
| `STEWARD_API_PROTOCOL` | いいえ | `openai-responses` | `agent.api_protocol` |
| `STEWARD_MODEL` | いいえ | `gpt-5.4` | `agent.model` |
| `STEWARD_AGENT_PROVIDER` | いいえ | `openai` | `agent.provider` |
| `STEWARD_LOG_LEVEL` | いいえ | `info` | `server.log_level` |

### Helm でインストール

chart はリリース時にのみ OCI アーティファクトとして公開されます（`ghcr.io/omagents/charts/steward:<version>`）。daemon の設定、設定が参照する secret、永続ボリュームを指定した `values.yaml` でインストールします。

```bash
helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <v> -f values.yaml
kubectl get pods -l app.kubernetes.io/name=steward
kubectl exec deploy/steward -c steward -- steward doctor --config /etc/steward/steward.yaml
```

最小限の `values.yaml`（デフォルト値は [`charts/steward/values.yaml`](https://github.com/omagents/steward/blob/main/charts/steward/values.yaml)）:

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

chart がデプロイするもの:

- `config` をそのまま `steward.yaml` として保持し、`/etc/steward/steward.yaml` に読み取り専用でマウントする `ConfigMap`。`secrets` は `Secret` としてレンダリングされ（または `existingSecret` で既存のものを再利用）、コンテナ環境変数に注入されます。`config` 内の `env:NAME` 参照はこれを解決します。
- `/var/lib/steward` にマウントされる `PersistentVolumeClaim`（`persistence`、デフォルト 10Gi、`ReadWriteOnce`）。
- レプリカを 1 つだけ持つ `Deployment`（`Recreate`。daemon は状態に対して単一書き込みロックを保持します）と、起動のたびに `steward db migrate --config /etc/steward/steward.yaml` を実行する `db-migrate` initContainer。これにより daemon と `doctor` は常に移行済みスキーマを見つけられます。
- コンテナのコマンド `steward run --config /etc/steward/steward.yaml`（イメージのデフォルト entrypoint は worker ロール）と `automountServiceAccountToken: false`。

### docker compose でインストール

[`deploy/compose/docker-compose.yaml`](https://github.com/omagents/steward/blob/main/deploy/compose/docker-compose.yaml) が完全な compose モデルです。同じイメージ、`command: steward run --config /etc/steward/steward.yaml`、`STEWARD_CONFIG=/etc/steward/steward.yaml`、`steward.yaml` が `env:NAME` で参照する secret を格納する任意の `.env` ファイル、`/etc/steward/steward.yaml` として読み取り専用でマウントされる `./steward.yaml`、`/var/lib/steward` の名前付きボリューム `steward-data`、`shm_size: 256m`、`privileged: true`。

```bash
mkdir -p ~/steward && cd ~/steward
curl -fsSLO https://raw.githubusercontent.com/omagents/steward/main/deploy/compose/docker-compose.yaml
# 本番環境ではイメージの digest を固定してください: docker-compose.yaml の `image:` を編集します。
# ./steward.yaml（下の「設定」を参照）と、env:NAME で参照する secret を含む .env を作成します:
#   STEWARD_GITHUB_TOKEN=...
#   STEWARD_MODEL_API_KEY=...
docker compose up -d
docker compose exec steward steward db migrate --config /etc/steward/steward.yaml
docker compose exec steward steward doctor --config /etc/steward/steward.yaml
```

compose には initContainer がないため、`doctor` の前に `steward db migrate` を自分で実行してください。実行中の daemon が一時的に書き込みロックを保持している場合はロックエラーが報告されるので、再試行するだけです。

### セキュリティコンテキストの要件

daemon コンテナは `privileged: true`（chart の `securityProfile: privileged`、compose の `privileged: true`）で、`allowPrivilegeEscalation: true` と `SYS_ADMIN` ケイパビリティ付きで実行されます。理由は daemon ではなくネストされたランタイムにあります。rootless Podman は worker ごとに新しい procfs と sysfs をマウントし、`/proc/sys` 配下の `ping_group_range` を書き込む必要がありますが、daemon コンテナ自身の `/proc` にマスク済みまたは読み取り専用のサブマウントがあると（containerd と Docker のデフォルト）、カーネルはこれらのマウントを拒否し、`operation not permitted` として現れます（kind で `crun` と `runc` の両方で確認済み）。chart の `securityProfile: restricted` は、マスク済み/読み取り専用の `/proc` パスを持たないランタイムでのみ使えます。

分離されたままの部分:

- daemon **プロセス**は決して root で実行されません。pod のセキュリティコンテキストは `runAsNonRoot: true`、uid/gid 10001（`fsGroup` 10001）で、イメージの `steward` ユーザーが状態ボリュームを所有します。
- worker コンテナは daemon の特権を一切継承しません。ネストされた rootless Podman 経由で `--network=none` により実行され、別のユーザー名前空間、SCM token なし、daemon の秘密情報なし、実際のモデルキーなしで動作します。マウントされるのはタスクワークスペースと egress の Unix ソケットだけで、すべてのモデル呼び出しは短期間のプロキシ token を持ちます。
- daemon pod はサービスアカウント token をマウントしません（`automountServiceAccountToken: false`）。ブランチを push したりプロバイダーの書き込み API を呼び出したりできるのは、信頼できる daemon 側の Publisher だけです。

## 設定

daemon の設定は 1 つの `steward.yaml` です（`version: 1`。[`config/steward.example.yaml`](https://github.com/omagents/steward/blob/main/config/steward.example.yaml) を参照）。chart では `config` 値（ConfigMap にレンダリング）、compose では `./steward.yaml` です。コンテナ内の状態パスは永続ボリューム上（`/var/lib/steward/...`）に置く必要があり、ホームディレクトリ下は使えません。

secret はインラインではなく参照で指定します。`env:NAME` はコンテナ環境変数を読み取り（Helm の `secrets`/`existingSecret`、compose の `.env`）、`file:/path` はコンテナ内のファイルを読み取り、リテラル値は警告付きでのみ受け入れられます。ループバック以外のプロバイダー URL と上流 URL は HTTPS を使う必要があり、資格情報を埋め込むことはできません。

```yaml
version: 1

server:
  name: steward
  state_dir: /var/lib/steward/state   # チケット、メモリ、SQLite データベース、worker ストレージ、書き込みロック
  poll_interval_seconds: 60
  log_level: info

storage:
  backend: sqlite                      # sqlite（デフォルト）または postgres
  sqlite_path: /var/lib/steward/state/state.db
  # postgres_dsn: env:STEWARD_DATABASE_URL   # backend が postgres の場合に必須

providers:                             # github | gitea | gitlab
  - name: github
    type: github
    url: https://github.com
    auth_type: token                   # token（全プロバイダー）または github_app（GitHub のみ）
    token: env:STEWARD_GITHUB_TOKEN
    # auth_type: github_app
    # app_id: 123456
    # installation_id: 789012
    # private_key: file:/etc/steward/github-app.pem
  - name: gitea
    type: gitea
    url: https://gitea.example.com
    token: env:STEWARD_GITEA_TOKEN
    wip_prefixes: ["WIP: ", "[WIP] "]  # サーバー側の WORK_IN_PROGRESS_PREFIXES と一致させる必要があります
  - name: gitlab
    type: gitlab
    url: https://gitlab.example.com
    token: env:STEWARD_GITLAB_TOKEN

agent:
  runtime: pi-rpc
  sandbox: podman                      # すべての draft-pr リポジトリで必須。process は observe/テスト専用
  image: ghcr.io/omagents/steward@sha256:<digest>   # 配布イメージそのもの。digest を固定
  container_uid: 10001
  container_gid: 10001
  container_socket_path: /var/lib/steward/state/run/egress.sock   # worker が egress proxy に接続する socket
  provider: openai                     # 上流/認可プロバイダー
  api_protocol: openai-responses       # openai-completions | openai-responses | anthropic-messages
  model: gpt-5.4
  model_proxy_url: http://127.0.0.1:18765   # コンテナ内 forwarder。origin のみ。/v1 サフィックスなし
  proxy_token_ttl_seconds: 3600        # worker は短期間のプロキシ token のみ保持します
  max_patch_bytes: 2097152
  max_worker_output_bytes: 8388608
  timeout_seconds: 3600

egress_proxy:
  socket_path: /var/lib/steward/state/run/egress.sock   # daemon が状態ディレクトリの隣に作成
  model_upstream_url: https://api.openai.com             # origin のみ
  model_upstream_token: env:STEWARD_MODEL_API_KEY
  model_auth_header: Authorization      # Authorization または x-api-key
  max_requests_per_task: 100
  max_total_tokens_per_task: 500000
  max_response_bytes_per_task: 16777216
  model_allowed_methods_paths:
    - [POST, /v1/chat/completions]
    - [POST, /v1/responses]
    - [POST, /v1/messages]
  osv_upstream_url: https://api.osv.dev
  osv_proxy_prefix: /osv
  osv_allowed_methods_paths:
    - [POST, /v1/query]
    - [POST, /v1/querybatch]
    - [GET, /v1/vulns/*]
  allowed_routes: [model, osv]          # 推論と OSV のみ

retro:
  enabled: false                        # true の場合、target_repo は設定済みリポジトリの key である必要があります
  target_repo: ""
  interval_days: 7

repos:
  - url: https://github.com/openstor/openstor   # host は指定プロバイダーと一致する必要があります
    provider: github
    language: go
    mode: observe                       # observe | draft-pr。まず observe から始めます
    required_checks: [test]             # draft-pr では空でない required_checks が必要です（または allow_empty_required_checks: true）
    approval_gated_checks: []           # 人間が承認するデプロイ/secret ジョブ。required_checks と重複してはいけません
    non_blocking_checks: []             # 情報提供用チェック。required_checks と重複してはいけません
    review: false                       # デフォルトはオフ。steward/ ブランチと allowed_authors のみ。fork は対象外
    review_draft: false
    allowed_authors: []                 # 例: [duanhongyi]
    security:                           # OSV セキュリティ更新
      ecosystem: none                   # go | python | node | helm | docker | none
      feeds: [osv]
      interval_hours: 168
    janitor: false                      # 定期的な小規模リファクタリング
    janitor_interval_hours: 168
    protected_paths: []
```

ローダー（`src/steward/config.py`）が強制する主なルール: `version` は `1` でなければなりません。`providers[].type` は `github`、`gitea`、`gitlab` のいずれかです。`auth_type` はすべてのプロバイダーで `token`、`github_app` は GitHub のみで利用できます（その場合は `app_id`、`installation_id`、`private_key` が必要です）。`repos[].provider` は設定済みプロバイダー名で、リポジトリの host はそれと一致する必要があります。`mode` は `observe` または `draft-pr` で、`draft-pr` には `agent.sandbox: podman` と、`allow_empty_required_checks: true` がない限り空でない `required_checks` が必要です。`agent.sandbox` は `podman` または `process` です。`agent.api_protocol` は上記 3 値のいずれかです。`egress_proxy.socket_path`、`model_upstream_url`、`model_upstream_token` は必須です。`storage.backend` は `sqlite` または `postgres`（後者には `postgres_dsn` が必要）です。`retro.enabled` には、`retro.target_repo` が設定済みリポジトリの key であることが必要です。任意のレベルの不明なキーは拒否されます。`@sha256:` digest のない `agent.image` とリテラルの secret は警告付きで読み込まれます。

起動前に検証します:

```bash
steward validate-config --config /etc/steward/steward.yaml
```

すべての警告を出力し、続いて `configuration valid: <n> provider(s), <m> repositor(y/ies)` を出力します。エラーの場合は最初の `config error` を示して終了コード 1 で終わります。

## 検証

`steward db migrate` の後、daemon コンテナ内で `steward doctor` を実行します。Helm では `kubectl exec deploy/steward -c steward -- steward doctor --config /etc/steward/steward.yaml`、compose では `docker compose exec steward steward doctor --config /etc/steward/steward.yaml` です。すべてのチェックが通過した場合のみ終了コード 0 になり、チェックごとに 1 行を出力します:

- **スキーマ移行状態** —— `database schema version <n> is current`、または `database schema is not migrated ...; run `steward db migrate``（このチェック自体は DDL を実行しません）。
- **プロバイダー認証** —— 各プロバイダー token をプラットフォームで検証します（`provider <name>: authenticated as <login>`）。GitHub App 認証はインストールーションの bot アカウント（`{slug}[bot]`）を解決します。
- **リポジトリプローブ** —— 各 `repos[]` エントリをプロバイダー API 経由でプローブします。リポジトリメタデータ、check/status/ログ読み取り（GitHub: `check-runs`、コミットステータス、Actions 実行。プライベートリポジトリで `check-runs` が 403 になるとチェックは失敗します）、GitHub のデフォルト Actions ワークフロー権限、GitLab の保護タグ。API で確認できなかったものは警告になります。
- **固定 worker イメージ内の Pi CLI 分離フラグ** —— ネストされた rootless ランタイム経由で `podman run --rm --network=none <agent.image> pi --help` を実行し（初回は worker イメージを pull します）、出力に必須フラグ（`--mode`、`--no-session`、`--no-context-files`、`--no-extensions`、`--no-skills`、`--tools`）が含まれることを確認します。
- **モデルプロキシのスモークチェック** —— `egress_proxy.socket_path` の隣に専用ソケットで一時的な egress proxy を起動し、プロキシ token を発行して失効させ、ソケットを削除します。`doctor` が実際のモデルキーを上流へ送ることはありません。
- **Retro に関する注記** —— `retro.enabled` が設定されている場合、対象リポジトリの required checks が Draft 変更リクエストで実行される必要があるという注意。

observe のみで `agent.sandbox: process` の構成は Podman/Pi チェックをスキップします。

## 運用

daemon は `steward run --config /etc/steward/steward.yaml` です（chart と compose はどちらもこれを起動します）。`steward run --once` は 1 回のポーリングを実行して JSON サマリーを出力します。以下のコマンドはすべて `--config <path>` を受け付け（`STEWARD_CONFIG` からも取得可）、`kubectl exec` または `docker compose exec` でコンテナ内から実行します。

```bash
steward ticket list --config /etc/steward/steward.yaml        # work key、kind、status、attempt、reset generation
steward scan --once --kind issue --config /etc/steward/steward.yaml   # 読み取り専用: 候補作業を一覧表示し、プロバイダーに書き込みません
```

- `steward ticket list` は各チケットの状態（`needs_human`、`superseded`、`waiting_ci` など）、attempt と reset generation、依存関係レビューチケットの判定を表示します。
- `steward scan [--once] [--kind issue|reply|ci-fix|ready|review|dep-review|janitor|security|retro]` は設定済みプロバイダーを読み取り、候補作業項目の JSON リストとエラーを出力します。プラットフォームにもチケットストアにも何も書き込みません。
- 停止した作業にはオペレーターによる明示的なリセットが必要です: `steward ticket reset --work-key <key> --config ...`（ライブのブランチ head が最後に公開した head と異なる場合は `--adopt-head <sha>` を、クローズ済みだが未マージの変更リクエストの後に再実装する場合は `--reopen-closed-cr` を追加）、および人間による push を記録する `steward ticket adopt-head --repo <repo_key> --cr <n> --sha <sha> --config ...`。[デプロイ手順書](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) に正確なルールがあります（先に `steward:needs-human`/`steward:skip` を削除する必要があり、アクティブなチケットはリセットできず、マージ済みの変更リクエストは再オープンされません）。
- Retro メモリはデータであり権威ではありません: `steward memory list --pending`、`steward memory approve --id <id>`、`steward memory reject --id <id>`、`steward memory search <query>`、`steward memory export --dir <dir>`。承認済みのエントリのみがプロンプトに注入されます。`steward retro --once` は 1 回の retro サイクルを実行します。[retro 手順書](https://github.com/omagents/steward/blob/main/docs/runbooks/retro-and-evolution.md) にレビューフローがあります。
- `steward run --once`、`steward retro --once`、`steward db migrate` は daemon の単一書き込みロック（`state_dir` 内の `steward.lock`）を取得します。daemon がサイクル中にこれらを実行しないでください。先に Deployment をゼロにスケールダウン（`kubectl scale deployment/steward --replicas=0`）するか `docker compose stop steward` を実行し、その後 daemon を復帰させます。

各種データの格納場所:

- daemon の出力はコンテナの stdout/stderr に出ます: `kubectl logs -f deploy/steward` または `docker compose logs -f steward`。daemon のログファイルは別途ありません。
- 永続化が必要なものはすべて `/var/lib/steward` ボリューム上にあります: `server.state_dir`（SQLite データベース、チケット、メモリ、書き込みロック、egress ソケット、リポジトリごとの worker ワークスペースとそのタスク成果物）、worker イメージのネストされたコンテナストレージ。PostgreSQL 使用時は状態データベースだけが `storage.postgres_dsn` に移ります。
- 新しいリポジトリは `mode: observe` で開始し、ログで `steward scan --once` と完全なポーリングサイクルを確認してから、[パイロット手順書](https://github.com/omagents/steward/blob/main/docs/runbooks/pilot-openstor.md) に従って `draft-pr` に切り替えます。

## アップグレードとロールバック

- **Helm。** chart のバージョンを固定し、計画的に更新します: `helm upgrade --install steward oci://ghcr.io/omagents/charts/steward --version <new-v> -f values.yaml`（`image.tag` と `agent.image` の digest も更新します）。`db-migrate` initContainer は起動のたびに実行されます。ロールバックは `helm history steward` と `helm rollback steward <revision>` で行います。状態を失わずに停止するには `kubectl scale deployment/steward --replicas=0` です（PVC は保持されます）。
- **docker compose。** `image:` を新しい digest 固定リリースに変更して `docker compose up -d` を実行し、その後 `docker compose exec steward steward db migrate --config /etc/steward/steward.yaml` を実行します。ロールバックは前のイメージ digest を復元して `docker compose up -d` を再実行します。`docker compose stop steward` は daemon を停止し、`steward-data` ボリュームを保持します。
- **worker イメージ。** `agent.image` は、新しいまたは前の digest を指すように変更して daemon を再起動することで、独立してアップグレード/ロールバックできます。daemon が初回使用時にネストされたストレージへ pull します。
- **緊急停止。** すべてのリポジトリを `mode: observe` にして再起動するか、リポジトリを `repos` から削除します。Issue や変更リクエストに `steward:skip` または `steward:needs-human` ラベルを付けるとその作業を停止できます。token のローテーションは、chart の `secrets`/`existingSecret` または compose の `.env` を更新して再起動することを意味します。

## トラブルシューティング

- **ネストされた Podman が `/proc` や `/sys` のマウントで `operation not permitted` になる。** daemon コンテナがネストされたランタイムに対して十分な特権を持っていません。カーネルは、daemon コンテナ自身の `/proc` と `/sys` が完全に可視な場合にのみ、rootless Podman による新しい procfs/sysfs のマウントを許可します。chart の `securityProfile: privileged`（`privileged: true`、`allowPrivilegeEscalation: true`、`SYS_ADMIN`）と compose ファイルの `privileged: true` を維持してください。`securityProfile: restricted` は、マスク済み/読み取り専用の `/proc` パスを持たないランタイムでのみ代替手段になります。この状態では `doctor` は Pi CLI チェックで fail closed します。
- **worker イメージを pull できない（`doctor` が `could not run 'pi --help' inside the pinned image` を報告する、またはネストされた pull が拒否される）。** daemon には `ghcr.io` への通信が必要で、`ghcr.io/omagents/steward` パッケージが pull する側から読み取り可能でなければなりません。プライベートパッケージは匿名で pull できません。パッケージを公開する（または `/var/lib/steward` ボリュームにイメージを事前に配置する）か、daemon pod 自身のイメージについては chart で `image.pullSecrets` を設定してください。`kubectl exec deploy/steward -c steward -- podman pull <agent.image>` で検証できます。
- **別のホストから GitLab の `/-/readiness` や `/-/health` にアクセスすると 403 になる。** GitLab はデフォルトで readiness/health エンドポイントを `127.0.0.0/8` に制限しています。別のアドレスからのプローブは `gitlab.rb` の `gitlab_rails['monitoring_whitelist']` で許可する必要があります。これは独自の GitLab 監視に影響するもので、Steward の API 呼び出し（token 付きの `/api/v4` を使用）には影響しません。
- **`doctor` や `scan` が `database schema is not migrated ... run `steward db migrate`` を出す。** スキーマが遅れています。chart では `db-migrate` initContainer が起動のたびに移行を適用します（`kubectl logs <pod> -c db-migrate` を確認）。compose では `docker compose exec steward steward db migrate --config /etc/steward/steward.yaml` を実行し、daemon がサイクル中でロックエラーが出たら再試行してください。`doctor` と `scan` が自ら移行することはありません。
- **push 直後に GitLab の変更リクエストの diff やパイプラインが見つからない。** GitLab は MR diff と head パイプラインの関連付けを非同期（Sidekiq）で計算します。diff エンドポイントが一時的に 500 を返したりエントリなしになったり、`head_pipeline` が一時的に未設定になることがあります。有界な待機と再試行は正常です。Steward は折りたたまれた、または大きすぎる diff については推測せず fail closed します。
- **`steward run --once`、`steward retro --once`、`steward db migrate` が `lock error` を出す。** 別のプロセスが単一書き込みロックを保持しています。daemon を停止し（`kubectl scale deployment/steward --replicas=0` または `docker compose stop steward`）、コマンドを実行してから daemon を復帰させてください。
- **起動時に `config error`。** ローダーは不明なキー、ループバック以外の HTTPS でない URL、URL に埋め込まれた資格情報、変数が未設定の `env:NAME` 参照、`agent.sandbox: podman` がない、または `required_checks` のない `draft-pr` リポジトリを拒否します。正確なメッセージは `steward validate-config --config /etc/steward/steward.yaml` で確認してください。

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

## ステータスレポートの出力先

Steward は専用のステータスリポジトリで、運用者向けのステータス issue を最新に保つことができます。レポートは一方向の出力です。Steward は概要 issue を 1 つ書き換え、人手が必要な項目ごとに追跡 issue を 1 つ作成します。コメントやコマンドを読み返すことはありません。

```yaml
status_reports:
  drycc-status:
    provider: github                # provider name, as in repos[]
    repo: https://github.com/drycc/steward-status
    issue_title: Steward status     # default
    min_interval_seconds: 300       # minimum seconds between overview rewrites
    # webhook:                      # optional chat sink; absent = disabled
    #   url: env:STEWARD_STATUS_WEBHOOK_URL   # secret reference; https for non-loopback hosts, no redirects
    #   format: slack               # slack (default) | json
    #   events: [overview, track_open, track_close]   # default: all three

repos:
  - url: https://github.com/drycc/steward-status
    provider: github
    mode: draft-pr                  # status repository; not scanned, runs no workers
  - url: https://github.com/drycc/builder
    provider: github
    mode: observe
    status_report: drycc-status     # report this repository under this alias
```

- `status_reports` の別名は provider の**名前**で指定します（provider タイプで指定する `dependency_bots` とは異なります）。すべての別名は少なくとも 1 つのリポジトリから参照される必要があり、参照されない別名は読み込み時に拒否されます。
- ステータスリポジトリは許可リストにある `draft-pr` リポジトリである必要があります。worker の安全性要件（`required_checks`、`agent.sandbox: podman`）は適用されず、保守設定（`review`、`janitor`、`security.ecosystem`、`dependency_review`）を持ってはいけません。
- 閲覧者ポリシー：ステータスリポジトリの閲覧範囲は、そこへ報告するどのリポジトリよりも厳しいか同等でなければなりません。レポートにはリポジトリ名、ticket の種類と状態、リンク、無害化されたタイトルと理由が含まれ、秘密情報は含まれません。
- 動作：概要の書き換えは報告対象の状態が変化した場合のみで、`min_interval_seconds` ごとに最大 1 回です。追跡 issue のタイトルは `[needs human] ...` で、項目が人手を必要としなくなると閉じられ、人が閉じた後は再び開かれません。`steward status [--alias <name>] [--json]` はレポートを読み取り専用で表示し、`steward doctor` は各別名と概要 issue の状態を一覧します。
- 任意のチャット webhook：`status_reports.<alias>.webhook` は状態変化（`overview`、`track_open`、`track_close`）ごとに Slack 互換（デフォルト `format: slack`）または汎用 JSON エンドポイントへ 1 件のメッセージを投稿します。イベントは最大 1 回だけ配信され、人が閉じた issue では送信されません。ペイロードはリポジトリキー、件数、リンク、クローズ理由のみを含み、issue タイトルや ticket の理由は含みません。URL はシークレットとして扱い（`env:`/`file:` を推奨、非 loopback は HTTPS、リダイレクト不追従、タイムアウト 10 秒）、呼び出すのは daemon のみです。閲覧者ポリシーはチャットチャネルにも適用されます。

## ドキュメントとリポジトリ

- [Steward リポジトリ](https://github.com/omagents/steward)
- [README と最小構成](https://github.com/omagents/steward/blob/main/README.ja.md)
- [設計仕様](https://github.com/omagents/steward/blob/main/docs/specs/2026-12-27-steward-design.md)
- [実装計画](https://github.com/omagents/steward/blob/main/docs/plans/2026-12-27-steward-implementation.md)
- [デプロイ手順](https://github.com/omagents/steward/blob/main/docs/runbooks/deployment.md) と [リポジトリ導入チェックリスト](https://github.com/omagents/steward/blob/main/docs/runbooks/onboarding-repo.md)
- [openstor パイロット go/no-go チェックリスト](https://github.com/omagents/steward/blob/main/docs/runbooks/pilot-openstor.md) と [プロバイダー ライブ E2E 手順書](https://github.com/omagents/steward/blob/main/docs/runbooks/provider-e2e.md)
- [コントリビューションガイド](https://github.com/omagents/steward/blob/main/CONTRIBUTING.md) と [セキュリティポリシー](https://github.com/omagents/steward/blob/main/SECURITY.md)
