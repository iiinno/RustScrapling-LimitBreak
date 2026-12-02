# Contributing to RustScrapling-LimitBreak

## 新規プレイブックの追加手順
1. `playbooks/<site>.playbook.json` を `contract_version: 1` 形式で作成します（`id`, `domain_pattern`, `preferred_tier`, `wait_selector`, `headers`, `extract_selectors`）。
2. 対象サイトに対して `rustscrapling auto <URL>` または `rustscrapling select` で抽出が成立することを確認します。
3. `python3 scripts/verify_plugins.py` を実行し、全スキーマ検証およびプラグイン実行テストが通ることを確認してから PR を作成してください。

## 新規プロバイダー／セッションプラグインの追加手順
1. `<dir>/<name>.plugin.json`（`contract_version: 1`）と実行可能スクリプトを追加します。
2. 標準入力から `{"contract_version":1,"action":"...","payload":{...}}` を受け取り、標準出力へ `{"contract_version":1,"ok":true,"data":{...}}` を返す契約を実装します。
3. 資格情報や API キーをリポジトリにハードコードしないでください。
