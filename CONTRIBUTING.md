# Contributing to RustScrapling-LimitBreak

## 新規プレイブックの追加と検証手順

1. `playbooks/<site-name>.playbook.json` を `schema_version = 1` で作成します。
2. 秘密情報（API キー、Cookie 生値、パスワード）は絶対にリポジトリに含めないでください。環境変数または本体の `LocalVault` を参照してください。
3. ローカルで契約検証を実行します:
   ```bash
   python3 scripts/verify_plugins.py
   ```
4. 対象サイトでの実取得テストを行う場合は、`rustscrapling` バイナリを用いて再現確認した上で PR を作成してください。
