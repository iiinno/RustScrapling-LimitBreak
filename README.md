# RustScrapling-LimitBreak

`iiinno/RustScrapling` のプラグイン機構（`schema_version = 1`）上で動作する、上級利用者向けの外部連携プラグイン・プレイブック・推奨設定プロファイル集です。

- **プロバイダ (`providers/`)**: RustXNG / SearXNG 検索プロバイダ、プロキシローテーション、検証対話支援アダプタ
- **セッション (`sessions/`)**: ブラウザプロファイル／ドメイン別セッションハンドオフ設定
- **プレイブック (`playbooks/`)**: サイト別の取得・抽出レシピ（`.playbook.json`）
- **設定プロファイル (`profiles/`)**: `speed`（速度優先）、`reliability`（成功率優先）、`low-load`（低負荷）
- **定期健全性チェック (`scripts/verify_plugins.py` + `.github/workflows/healthcheck.yml`)**: 壊れたプレイブック／プロバイダを検出し、GitHub Actions で自動 Issue 化します。
