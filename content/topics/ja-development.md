+++
title = "開発とリリース"
description = "リポジトリ構成、ビルドとテストのコマンド、オフラインcacheとパック済みインストールのゲート、ブラウザー検証、パッケージのリリース順。"
+++

## 開発

[`omagents/omagents`](https://github.com/omagents/omagents) リポジトリは、`packages/core`、`packages/opencode`、`packages/codex`、`packages/dsh`、`packages/pi`を含む非公開npm-workspacesルートです。リポジトリの`.opencode/plugins/index.js`は開発専用のre-exportだけで、製品コードは各パッケージにあります。Deep Researchテンプレートは`packages/core/skills/deep-research/templates/`にあります。

```bash
# すべてのルート・workspaceテスト
npm test

# オフラインのライフサイクル評価（core、LSP navigation/recovery、またはall）
npm run test:eval -- --suite all

# DSHをビルドしてテスト
npm run build --workspace @omagents/omagents-dsh && npm test --workspace @omagents/omagents-dsh

# オフラインcache sealを検証してから、パック済みartifactとブラウザーフローを検証
npm run cache:seal:offline
npm run pack:all
npm run test:packed
npm run test:browser
```

ネットワークを使用できるのは明示的な準備コマンド`npm run cache:seed`と`npm run browser:install`だけです。`npm run test:packed`は既存のオフラインsealを必要とし、依存関係やfingerprintが欠けている場合は即座に失敗します。`npm run test:browser`は`OMAGENTS_PLAYWRIGHT_EXECUTABLE`または事前準備済みの固定Chromiumのみを受け付けます。

すべてのリリースで1つの揃ったバージョンを使用し、**5つのパッケージすべてをまとめてビルド、テスト、パック、公開**する必要があります。順序は次で固定です。

`@omagents/core → @omagents/omagents → @omagents/omagents-codex → @omagents/omagents-dsh → @omagents/omagents-pi`

すべてのホストがCoreに依存するため、Coreを最初に公開します。ホストを順次公開するのは、ログと失敗処理を決定的にするためだけで、ホスト間の依存関係はありません。検証要件と現在のプラットフォーム/ブラウザー確認範囲は[CONTRIBUTING.md](https://github.com/omagents/omagents/blob/main/CONTRIBUTING.md)を参照してください。

## アンインストール

選択したホストのplugin管理機能を使って、対応するOmAgentsパッケージを削除または無効にしてください。DSHでは、パッケージルートを指す`@omagents/omagents-dsh` Loader行を無効にすると、HostとWeb Clientの両方が無効になります。Piでは`pi remove @omagents/omagents-pi`を実行するか、`~/.pi/agent/settings.json`からエントリを削除します。Coreはインストール済みホストの依存関係としてのみ残ります。Python環境は自動削除されません。

## ライセンス

MIT — [LICENSE](https://github.com/omagents/omagents/blob/main/LICENSE)を参照してください。
