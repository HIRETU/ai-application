import streamlit as st
from utils.gemini import generate


def render():
    st.header("✍️ ブログ記事執筆")
    st.caption("テーマを入力すると、構成付きのブログ記事を生成します。")

    col1, col2 = st.columns([2, 1])

    with col1:
        topic = st.text_input("記事のテーマ・タイトル", placeholder="例: 初心者向けPython入門ガイド", max_chars=200)
        keywords = st.text_input("含めたいキーワード（任意）", placeholder="例: Python, プログラミング, 初心者", max_chars=200)
        target = st.text_input("ターゲット読者（任意）", placeholder="例: プログラミング未経験の社会人", max_chars=200)

    with col2:
        tone = st.selectbox("文体", ["わかりやすく丁寧", "カジュアル・親しみやすい", "プロフェッショナル・格式ある", "ユーモラス"])
        length = st.selectbox("記事の長さ", ["短め（500字程度）", "普通（1000字程度）", "長め（2000字程度）"])

    if st.button("記事を生成する", type="primary", use_container_width=True):
        if not topic:
            st.warning("テーマを入力してください。")
            return

        length_map = {
            "短め（500字程度）": "500字程度",
            "普通（1000字程度）": "1000字程度",
            "長め（2000字程度）": "2000字程度",
        }

        prompt = f"""あなたはプロのブログライターです。以下の条件でブログ記事を執筆してください。

テーマ: {topic}
文体: {tone}
文字数: {length_map[length]}
{"ターゲット読者: " + target if target else ""}
{"含めるキーワード: " + keywords if keywords else ""}

記事には以下を含めてください:
- 魅力的な見出し（H1）
- 導入部（読者の興味を引く書き出し）
- 本文（複数のセクションに分けて、見出しをつける）
- まとめ

マークダウン形式で出力してください。"""

        with st.spinner("記事を生成中..."):
            try:
                result = generate(prompt)
                st.markdown("---")
                st.markdown(result)
                st.download_button(
                    "テキストをダウンロード",
                    data=result,
                    file_name="blog_article.md",
                    mime="text/markdown",
                )
            except Exception as e:
                st.error(f"エラーが発生しました: {e}")
