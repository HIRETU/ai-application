import os
import streamlit as st
from tools import blog_writer, email_reply, summarizer, sns_post, proofreader, translator

st.set_page_config(
    page_title="AI ライティングツール",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    [data-testid="stSidebar"] {
        background-color: #1e1e2e;
    }
    [data-testid="stSidebar"] * {
        color: #cdd6f4 !important;
    }
    .stRadio > label {
        font-size: 0.95rem;
    }
    div[data-testid="stRadio"] > div {
        gap: 0.3rem;
    }
    .block-container {
        padding-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

TOOLS = {
    "✍️  ブログ記事執筆": blog_writer.render,
    "📧  メール返信生成": email_reply.render,
    "📝  文章要約": summarizer.render,
    "📱  SNS投稿作成": sns_post.render,
    "🔍  文章校正": proofreader.render,
    "🌐  翻訳": translator.render,
}

with st.sidebar:
    st.markdown("## ✍️ AI ライティングツール")
    st.markdown("---")
    st.markdown("**Gemini API キー**")
    api_key_input = st.text_input(
        "APIキー",
        type="password",
        placeholder="AIza...",
        value=st.session_state.get("api_key", os.getenv("GEMINI_API_KEY", "")),
        label_visibility="collapsed",
    )
    if api_key_input:
        st.session_state["api_key"] = api_key_input
        st.success("APIキー設定済み", icon="✅")
    else:
        st.warning("APIキーを入力してください", icon="⚠️")
    st.markdown("---")
    st.markdown("**ツールを選択**")
    selected = st.radio(
        label="tool_selector",
        options=list(TOOLS.keys()),
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.caption("Powered by Gemini 2.5 Flash")

TOOLS[selected]()
