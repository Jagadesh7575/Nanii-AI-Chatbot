"""
Sidebar component: conversation management, file upload, export, and personalization.
"""

import streamlit as st
from config import AVAILABLE_MODELS, RESPONSE_STYLES
from services.file_service import extract_text_from_upload
from utils.helpers import export_chat_markdown
from utils.storage import (
    create_conversation,
    delete_conversation,
    list_conversations,
    load_conversation,
    rename_conversation,
    save_settings,
)


def render_sidebar(api_key: str | None) -> None:
    """Render the complete sidebar."""
    settings = st.session_state.settings

    with st.sidebar:
        st.title(f"🤖 {settings['bot_name']}")
        st.caption("Your Smart Companion, Always Ready.")
        if api_key:
            st.success("Gemini API: Connected", icon="✅")
        else:
            st.error("Gemini API: Missing Key", icon="⚠️")

        # New Chat & Clear Chat
        col1, col2 = st.columns(2)
        with col1:
            if st.button("➕ New Chat", use_container_width=True):
                new_conv = create_conversation()
                st.session_state.current_conv_id = new_conv["id"]
                st.session_state.messages = []
                st.rerun()
        with col2:
            if st.button("🗑 Clear", use_container_width=True):
                st.session_state.messages = []
                conv = load_conversation(st.session_state.current_conv_id)
                if conv:
                    conv["messages"] = []
                    from utils.storage import save_conversation

                    save_conversation(conv)
                st.rerun()

        st.divider()

        # Saved Conversations
        st.subheader("💬 Conversations")
        conversations = list_conversations()
        if conversations:
            conv_titles = {c["id"]: c["title"] for c in conversations}
            conv_ids = [c["id"] for c in conversations]
            current_idx = (
                conv_ids.index(st.session_state.current_conv_id)
                if st.session_state.current_conv_id in conv_ids
                else 0
            )
            selected_id = st.selectbox(
                "Select conversation",
                options=conv_ids,
                index=current_idx,
                format_func=lambda cid: conv_titles.get(cid, "New Chat"),
                label_visibility="collapsed",
            )
            if selected_id != st.session_state.current_conv_id:
                loaded = load_conversation(selected_id)
                if loaded:
                    st.session_state.current_conv_id = loaded["id"]
                    st.session_state.messages = loaded.get("messages", [])
                    st.rerun()

            # Rename / Delete
            with st.expander("Manage current chat"):
                new_name = st.text_input(
                    "Rename",
                    value=conv_titles.get(st.session_state.current_conv_id, "New Chat"),
                    key="rename_input",
                )
                c_ren, c_del = st.columns(2)
                with c_ren:
                    if st.button("Save Name", use_container_width=True):
                        rename_conversation(st.session_state.current_conv_id, new_name)
                        st.rerun()
                with c_del:
                    if st.button("Delete Chat", use_container_width=True):
                        delete_conversation(st.session_state.current_conv_id)
                        remaining = list_conversations()
                        if remaining:
                            loaded = load_conversation(remaining[0]["id"])
                            st.session_state.current_conv_id = loaded["id"]
                            st.session_state.messages = loaded.get("messages", [])
                        else:
                            new_conv = create_conversation()
                            st.session_state.current_conv_id = new_conv["id"]
                            st.session_state.messages = []
                        st.rerun()

        # Export Chat
        if st.session_state.messages:
            current_title = "Chat Export"
            for c in conversations:
                if c["id"] == st.session_state.current_conv_id:
                    current_title = c["title"]
                    break
            md_export = export_chat_markdown(current_title, st.session_state.messages)
            st.download_button(
                "📥 Export Chat (.md)",
                data=md_export,
                file_name=f"{current_title.lower().replace(' ', '_')}.md",
                mime="text/markdown",
                use_container_width=True,
            )

        st.divider()

        # File Upload
        st.subheader("📎 Attach Document")
        uploaded = st.file_uploader(
            "PDF, TXT, CSV, PY, MD, JSON",
            type=["pdf", "txt", "csv", "py", "md", "json"],
            label_visibility="collapsed",
        )
        if uploaded is not None:
            text, err = extract_text_from_upload(uploaded)
            if err:
                st.error(err)
                st.session_state.file_context = ""
                st.session_state.file_name = ""
            else:
                st.session_state.file_context = text
                st.session_state.file_name = uploaded.name
                st.info(f"Attached: `{uploaded.name}` ({len(text):,} chars)")
        else:
            st.session_state.file_context = ""
            st.session_state.file_name = ""

        st.divider()

        # Personalization & Model Settings
        with st.expander("⚙️ Settings & Personalization"):
            bot_name = st.text_input("Chatbot Name", value=settings["bot_name"])
            user_name = st.text_input("Your Name (optional)", value=settings["user_name"])
            model = st.selectbox(
                "Gemini Model",
                options=AVAILABLE_MODELS,
                index=AVAILABLE_MODELS.index(settings["model"])
                if settings["model"] in AVAILABLE_MODELS
                else 0,
            )
            style = st.selectbox(
                "Response Style",
                options=list(RESPONSE_STYLES.keys()),
                index=list(RESPONSE_STYLES.keys()).index(settings["response_style"])
                if settings["response_style"] in RESPONSE_STYLES
                else 0,
            )
            temperature = st.slider(
                "Creativity (Temperature)",
                min_value=0.0,
                max_value=1.5,
                value=float(settings["temperature"]),
                step=0.1,
            )
            voice_enabled = st.toggle(
                "Enable Voice Features (Mic & TTS)",
                value=bool(settings.get("voice_enabled", False)),
            )

            if st.button("💾 Save Settings", use_container_width=True):
                updated = {
                    "bot_name": bot_name.strip() or "Nanii",
                    "user_name": user_name.strip(),
                    "model": model,
                    "response_style": style,
                    "temperature": temperature,
                    "voice_enabled": voice_enabled,
                }
                st.session_state.settings = updated
                save_settings(updated)
                st.success("Settings saved!")
                st.rerun()
