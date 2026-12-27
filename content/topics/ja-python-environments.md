+++
title = "Python 環境"
description = "永続OmAgents base環境、オンデマンドのプロジェクトoverlay、インタープリターのドリフト修復、自動とオンデマンドのパッケージ。"
+++

## Python環境

永続agent baseで自動provisionされるのは`jinja2`だけです。MarkItDownやPlaywrightなどのオプションPythonツールは、対応するskillが必要とするときに**オンデマンドでインストール**され、自動セットアップには含まれません。project依存関係はオンデマンドoverlayを使用し、既存project `.venv`を変更する必要はありません。

環境の選択、クロスプラットフォームパス、CLI手順は`agents-python-tools` skillを参照してください。projectコマンドは[`omagents/omagents`](https://github.com/omagents/omagents)リポジトリの`packages/core/hooks/project-venv.js`に実装されています。baseとproject環境のどちらも自動削除されません。

base環境はバージョン管理ツールのラッパーではなく具体的なinterpreterから作成されるため、nix/Homebrewの更新で既存環境が別のPythonを指すことはありません。すでにずれている場合は、次にPythonを使うリクエストが`pyvenv.cfg`に基づいてinterpreterのリンクをその場で修復します。修復できない場合は`No module named pip`だけで終わらせず、正確な再作成コマンドを返します。`omagents-pi-doctor`も同じずれを報告します。Piは起動時にも何も出力しません。縮退状態（メモリ上のJob Board、skillやMCPの失敗、Pythonのprovisioning失敗）は`omagents`フッターのチップと`/ps`にだけ現れ、TUIの上に行が表示されることはありません。
