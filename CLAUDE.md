# CLAUDE.md

このファイルは、リポジトリ内のコードを扱う際に Claude Code (claude.ai/code) へ提供するガイダンスです。

## アプリの起動

```bash
streamlit run app.py
```

`http://localhost:8501` でアクセスできます。ファイル保存時にStreamlitが自動リロードするため、ほとんどの変更は再起動不要です。

## 環境セットアップ

`.env.example` を `.env` にコピーし、`GEMINI_API_KEY` を設定してください。キーは `utils/gemini.py` のインポート時に `python-dotenv` 経由で読み込まれます。

## アーキテクチャ

`app.py` が唯一のエントリーポイントです。サイドバーのラジオセレクターで表示名と `render()` 関数を対応付け、選択されたものを呼び出します。Streamlit の Pages 機能は使わず、全ツールを1ページのレイアウトで管理しています。

```
app.py                  ← サイドバーナビ、tools/*.render() を呼び出す
utils/gemini.py         ← gemini-2.5-flash を使う generate(prompt) 関数（API窓口）
tools/<tool>.py         ← それぞれ render() を1つ公開し、utils.gemini から generate をインポート
```

## 新しいツールの追加

1. `render()` 関数を持つ `tools/my_tool.py` を作成する。
2. `app.py` でインポートし、`TOOLS` 辞書にエントリーを追加する。

各ツールは同じパターンに従います：Streamlitウィジェットで入力収集 → プロンプト文字列を構築 → `generate(prompt)` を呼び出す → `st.markdown()` または `st.text_area()` で結果を表示 → `st.download_button()` でダウンロードを提供。

## モデルの変更

使用するGeminiモデルは `utils/gemini.py` の `MODEL_NAME = "gemini-2.5-flash"` で指定しています。ここを変更するだけで全ツールのモデルが切り替わります。

## プロンプト

プロンプトは各ツールの `render()` 関数内にf文字列としてインラインで記述しており、共通のテンプレートシステムはありません。`sns_post.py` のプラットフォーム別ルールはモジュールレベルの `PLATFORM_RULES` 辞書で管理しています。

## コーディング方針

- コメントは原則書かない。WHYが非自明な場合のみ1行で記述する
- 新機能追加時に既存ツールのコードを勝手にリファクタしない
- エラーハンドリングは既存パターン（`try/except` → `st.error(f"エラーが発生しました: {e}")`）を踏襲する
- 生成結果には必ず `st.download_button()` によるダウンロード機能を付ける
- ウィジェットの配置は `st.columns()` で横並びにし、縦長になりすぎないようにする

## 禁止事項

- `.env` ファイルはコミットしない
- Gemini API の呼び出しは必ず `utils/gemini.py` の `generate()` 経由にする（ツール内で直接 `genai` を使わない）
- Streamlit の Pages 機能（`pages/` ディレクトリ）は使わない。ツールの追加はすべて `TOOLS` 辞書への登録で行う
- 認証・データベースは追加しない（個人用ツールのためシンプルさを優先する）
- LLMの出力を `st.markdown()` で表示する際に `unsafe_allow_html=True` を絶対に指定しない（XSS リスク）

## ツール追加時のチェックリスト

新しいツールを追加する際は以下を確認する：

1. `tools/` にモジュールを作成し `render()` を実装
2. `app.py` の `TOOLS` 辞書に `"絵文字  ツール名": module.render` の形式で追加
3. 絵文字の後ろはスペース2つ（既存エントリに合わせる）
4. ダウンロードボタンのファイル名は英語スネークケース（例: `my_tool.txt`）
