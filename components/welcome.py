"""
Automatic time-aware welcome experience component.
"""

import streamlit as st
from utils.helpers import get_time_greeting

STARTER_PROMPTS = [
    "Explain Python decorators with a simple example",
    "Help me debug a Python function step by step",
    "Summarize key concepts of machine learning",
    "Brainstorm 3 creative project ideas for college",
]


def render_welcome_screen(bot_name: str, user_name: str = "") -> str | None:
    """
    Render the automatic welcome screen with time-based greeting.
    Returns a starter prompt if the user clicks one, else None.
    """
    greeting = get_time_greeting(user_name)

    st.markdown(
        f"""
        <div class="welcome-hero">
            <div class="welcome-greeting">{greeting}</div>
            <div class="welcome-subtitle">Welcome to <strong>{bot_name}</strong>! 👋 — <em>Your Smart Companion, Always Ready.</em></div>
            <div class="welcome-body">
                I'm {bot_name}, your personal AI assistant, ready to help you with coding, learning,
                research, problem-solving, brainstorming, and everyday tasks.<br><br>
                What would you like to explore today?
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.caption("Quick starters:")
    cols = st.columns(2)
    selected_prompt = None
    for idx, prompt in enumerate(STARTER_PROMPTS):
        with cols[idx % 2]:
            if st.button(prompt, key=f"starter_{idx}", use_container_width=True):
                selected_prompt = prompt

    return selected_prompt
