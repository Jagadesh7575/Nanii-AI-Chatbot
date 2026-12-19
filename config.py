"""
Central configuration and default settings for AI Chatbot 2.0.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
CONVERSATIONS_DIR = DATA_DIR / "conversations"
SETTINGS_FILE = DATA_DIR / "settings.json"
ASSETS_DIR = BASE_DIR / "assets"

# Ensure data directories exist
CONVERSATIONS_DIR.mkdir(parents=True, exist_ok=True)

# Gemini defaults
DEFAULT_MODEL = "gemini-3.5-flash-lite"
AVAILABLE_MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
]

# Response styles
RESPONSE_STYLES = {
    "Balanced": "Provide clear, well-structured, and helpful responses.",
    "Concise": "Be brief, direct, and to the point while remaining accurate.",
    "Detailed": "Provide thorough explanations with examples and step-by-step breakdowns.",
    "Tutor": "Explain concepts simply like a patient teacher, using analogies and checking understanding.",
}

DEFAULT_SETTINGS = {
    "bot_name": "Nanii",
    "user_name": "",
    "model": DEFAULT_MODEL,
    "response_style": "Balanced",
    "temperature": 0.7,
    "voice_enabled": False,
}


def get_api_key() -> str | None:
    """Retrieve the Gemini API key from environment variables."""
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key or api_key == "YOUR_API_KEY_HERE":
        return None
    return api_key
