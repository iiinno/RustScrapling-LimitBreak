# RustScrapling-LimitBreak

`RustScrapling` 本体のプラグイン機構（`contract_version: 1`）上で動作する、上級利用者向け拡張プラグイン・サイト別プレイブック・推奨設定プロファイル集です。

- **責任分離**: 外部サービス連携・API キー利用・サイト固有の抽出レシピはすべて本リポジトリで管理し、`iiinno/RustScrapling` 本体の配布物には含めません。
- **BYO 資格情報**: すべての資格情報・API キーは利用者ローカル（環境変数または `rustscrapling vault`）でのみ保持し、テレメトリ送信は行いません。

## 同梱内容
- `providers/`: 検索（RustXNG / SearXNG）・成功率重み付きプロキシローテーション・検証対話フック（すべて `contract_version: 1` JSON-over-stdin/stdout 準拠）
- `sessions/`: ローカルブラウザプロファイル取り込み＆ `SessionHandoff` 変換プラグイン
- `playbooks/`: `docs.rs` / `github.com` / 日本語ニュースポータル / 日本語 EC / 技術フォーラム向けプレイブック集
- `profiles/`: `speed.toml` / `reliability.toml` / `low-load.toml` / `rustxng-research.toml`
- `scripts/verify_plugins.py` & `.github/workflows/healthcheck.yml`: スキーマ検証＋実動作ラウンドトリップ検証＋定期ヘルスチェック

## クイックスタート
```bash
export RUSTSCRAPLING_PLUGIN_DIR=/path/to/RustScrapling-LimitBreak
rustscrapling plugin list
rustscrapling plugin run weighted-proxy-rotator select --payload '{"proxies":["http://p1:8080","http://p2:8080"]}'
python3 scripts/verify_plugins.py
```
