# ローカライズ保守

## 対象範囲と役割

音声認識モデル（`third-intelligence/Haas-ja-v1.5`）自体は**日本語専用**です。ローカライズ対象は README と Colab 操作 UI の表示テキストです。

- **公開対象**: `localization/set1_languages.json` に定義された active ISO 639 Set 1 **全183言語**
  - `en`: 英語正本 (`canonical`)
  - `ja`: レビュー済み日本語訳 (`reviewed`) → ルート `README.md` の表示元
  - その他181言語: 英語正本からの機械翻訳 (`machine-translated`、レビュー推奨)
- **対象外**:
  - 廃止済み ISO 639-1 コード `sh`
  - 地域・文字種バリアント（`zh-CN`, `zh-TW`, `pt-BR`, `pt-PT`, `sr-Latn` 等）

## 全文翻訳契約

英語正本（`locales/en.json`）から各 locale への翻訳は **1対1の全文翻訳** とします。要約・省略・英語自然文のフォールバック残置・他言語テキストの混入は許容しません。

- **構造一致**: `source/README.en.md` と `intro_markdown` の全見出し・段落・箇条書き・番号付き手順・コードブロック構造を1対1で保持する。
- **プレースホルダと構文**: `locales/en.json` の全 72 プレースホルダを網羅し、`{path}` 等のフォーマット変数や Python コメント接頭辞（`#`, `# @markdown`, `# @title`）を厳守する。生成 Notebook の全コードセルは `ast.parse()` を通過しなければならない。
- **技術識別子とリンク**: URL、モデル ID、変数名、設定値、コマンド、ファイル形式名などの技術識別子を保持する。各 localized README の Colab リンクは自身に対応する `notebooks/Haas_Japanese_Colab_<code>.ipynb` を指すこと。
- **メタデータ**: 機械翻訳 locale の `translation_source` は `Full translation machine-generated from English canonical source; review recommended.` とし、英語正本と一致する `canonical_source_sha256` を保持する。

## 正本更新時の保守手順

翻訳更新は通常 CI から分離した保守作業です。英語正本を変更した場合は次の順で更新します。

1. `source/README.en.md` または `notebooks/Haas_Japanese_Colab_en.ipynb` を編集する。
2. `python scripts/sync_from_english.py` を実行する（`locales/en.json` とテンプレートが更新され、他 locale はハッシュ不一致により自動で stale 化する）。
3. レビュー済み日本語訳（`locales/ja.json`）を更新し、`canonical_source_sha256` を最新化する。
4. その他 181 言語を次のいずれかで更新する。
   - **直接翻訳パッチ適用**: `python scripts/apply_direct_translations.py <patch.json ...>`（`en` / `ja` は保護対象で上書き不可）
   - **自動翻訳ヘルパー**: `python scripts/finalize_localization.py --plan` で対象を確認後、`--translate`（内部で `scripts/translate_full_locales.py` を呼び出し、完了後にビルド・検証・配布 ZIP 生成まで実行）
5. 生成物ビルドと検証を実行する。

```bash
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python -m unittest discover -s tests -v
python scripts/check_repository.py
```

## CI 検証ゲート

通常 CI（`.github/workflows/ci.yml`）はネットワークや翻訳 API キーを使わずに次を検証します。

- `active Set 1 = 183`、`locales = 183`（`en=canonical`, `ja=reviewed`, 他 181=`machine-translated`, pending/stale=0）
- `notebooks = 183`、ルート `README.md`（`ja`）＋ `docs/README/README.*.md`（182）
- 全 locale の freshness（`canonical_source_sha256`）、フォーマット変数、未置換 `{{...}}` トークン不在
- 全 Notebook の Python 構文、`cellView=form`、空出力、ランタイム不変条件
- 決定的再ビルド一致（LF 改行コード・`git diff --exit-code`）およびプライバシー／シークレット検査
