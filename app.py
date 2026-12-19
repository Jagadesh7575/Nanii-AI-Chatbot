"""
AI Chatbot 2.0 - Main Streamlit Application Entry Point.
"""

import streamlit as st
from config import ASSETS_DIR, get_api_key
from components.chat_interface import render_chat_interface
from components.sidebar import render_sidebar
from components.welcome import render_welcome_screen
from utils.storage import create_conversation, list_conversations, load_conversation, load_settings

# ---------------------------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Nanii AI",
    page_icon="🤖",
    layout="centered",
    initial_sidebar_state="expanded",
)

# Load custom dark theme CSS
css_path = ASSETS_DIR / "styles.css"
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Session State Initialization
# ---------------------------------------------------------------------------
if "settings" not in st.session_state:
    st.session_state.settings = load_settings()

if "current_conv_id" not in st.session_state:
    existing = list_conversations()
    if existing:
        loaded = load_conversation(existing[0]["id"])
        st.session_state.current_conv_id = loaded["id"]
        st.session_state.messages = loaded.get("messages", [])
    else:
        new_conv = create_conversation()
        st.session_state.current_conv_id = new_conv["id"]
        st.session_state.messages = []

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------------------------------------------------------------------------
# Render Application
# ---------------------------------------------------------------------------
api_key = get_api_key()
render_sidebar(api_key)

if not api_key:
    st.error(
        "**Gemini API Key Not Found.**\n\n"
        "Please add your API key to the `.env` file in the project root:\n\n"
        "```env\nGEMINI_API_KEY=your_actual_api_key_here\n```\n\n"
        "Then refresh this page."
    )
    st.stop()

pending_prompt = None
if not st.session_state.messages:
    pending_prompt = render_welcome_screen(
        bot_name=st.session_state.settings["bot_name"],
        user_name=st.session_state.settings.get("user_name", ""),
    )

render_chat_interface(api_key=api_key, pending_prompt=pending_prompt)
