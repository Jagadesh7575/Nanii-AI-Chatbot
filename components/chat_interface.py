"""
Main chat interface component: message rendering, streaming, regeneration, and voice input.
"""

import streamlit as st
from services.gemini_service import format_api_error, stream_response, transcribe_audio
from services.voice_service import render_tts_controls
from utils.helpers import current_timestamp
from utils.storage import load_conversation, save_conversation


def _persist_messages() -> None:
    """Save current session messages to the active conversation file."""
    conv_id = st.session_state.current_conv_id
    conv = load_conversation(conv_id)
    if conv is None:
        return
    conv["messages"] = st.session_state.messages
    # Auto-title from first user message if still "New Chat"
    if conv.get("title") == "New Chat" and st.session_state.messages:
        first_user = next(
            (m["content"] for m in st.session_state.messages if m["role"] == "user"),
            "",
        )
        if first_user:
            conv["title"] = first_user[:36] + ("..." if len(first_user) > 36 else "")
    save_conversation(conv)


def _handle_prompt(api_key: str, prompt_text: str) -> None:
    """Send a prompt to Gemini, stream the response, and persist both turns."""
    settings = st.session_state.settings
    cleaned = prompt_text.strip()
    if not cleaned:
        st.warning("Please enter a non-empty message.")
        return

    user_ts = current_timestamp()
    with st.chat_message("user"):
        st.markdown(cleaned)
        st.markdown(f'<div class="msg-meta">{user_ts}</div>', unsafe_allow_html=True)

    with st.chat_message("assistant"):
        try:
            stream = stream_response(
                api_key=api_key,
                model=settings["model"],
                messages=st.session_state.messages,
                prompt=cleaned,
                bot_name=settings["bot_name"],
                style_key=settings["response_style"],
                temperature=float(settings["temperature"]),
                file_context=st.session_state.get("file_context", ""),
            )
            reply = st.write_stream(stream)
            if not reply:
                reply = "I'm sorry, I couldn't generate a response."
            ai_ts = current_timestamp()
            st.markdown(f'<div class="msg-meta">{ai_ts}</div>', unsafe_allow_html=True)

            st.session_state.messages.append(
                {"role": "user", "content": cleaned, "timestamp": user_ts}
            )
            st.session_state.messages.append(
                {"role": "assistant", "content": reply, "timestamp": ai_ts}
            )
            _persist_messages()
        except Exception as err:
            st.error(format_api_error(err))


def render_chat_interface(api_key: str, pending_prompt: str | None = None) -> None:
    """Render message history, action controls, voice input, and chat input."""
    settings = st.session_state.settings
    voice_enabled = bool(settings.get("voice_enabled", False))

    # Render existing messages
    for idx, msg in enumerate(st.session_state.messages):
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            ts = msg.get("timestamp", "")
            if ts:
                st.markdown(f'<div class="msg-meta">{ts}</div>', unsafe_allow_html=True)

            if msg["role"] == "assistant" and voice_enabled:
                render_tts_controls(msg["content"], key_suffix=f"msg_{idx}")

    # Regenerate last response button
    if (
        st.session_state.messages
        and st.session_state.messages[-1]["role"] == "assistant"
        and len(st.session_state.messages) >= 2
    ):
        col_regen, _ = st.columns([1, 3])
        with col_regen:
            if st.button("🔁 Regenerate", use_container_width=True):
                last_user_msg = st.session_state.messages[-2]["content"]
                st.session_state.messages = st.session_state.messages[:-2]
                _persist_messages()
                _handle_prompt(api_key, last_user_msg)
                st.rerun()

    # Optional Voice Input
    voice_prompt = None
    if voice_enabled:
        audio_val = st.audio_input("🎙️ Voice Input (record and stop to send)")
        if audio_val is not None:
            audio_bytes = audio_val.getvalue()
            if audio_bytes != st.session_state.get("last_audio_bytes"):
                st.session_state.last_audio_bytes = audio_bytes
                with st.spinner("Transcribing voice..."):
                    try:
                        voice_prompt = transcribe_audio(
                            api_key=api_key,
                            model=settings["model"],
                            audio_bytes=audio_bytes,
                        )
                    except Exception as err:
                        st.error(format_api_error(err))

    # Process starter prompt, voice prompt, or typed chat input
    typed_prompt = st.chat_input("Type your message here...")
    active_prompt = pending_prompt or voice_prompt or typed_prompt
    if active_prompt:
        _handle_prompt(api_key, active_prompt)
        if pending_prompt or voice_prompt:
            st.rerun()
