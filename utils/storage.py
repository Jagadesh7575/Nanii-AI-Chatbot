"""
Local JSON storage for conversations and user preferences.
Optimized for minimal memory footprint on MacBook Air M1.
"""

import json
import uuid
from datetime import datetime
from pathlib import Path
from config import CONVERSATIONS_DIR, SETTINGS_FILE, DEFAULT_SETTINGS


def load_settings() -> dict:
    """Load user preferences from local JSON, falling back to defaults."""
    settings = DEFAULT_SETTINGS.copy()
    if SETTINGS_FILE.exists():
        try:
            with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
                saved = json.load(f)
            if isinstance(saved, dict):
                settings.update(saved)
        except (OSError, json.JSONDecodeError):
            pass
    return settings


def save_settings(settings: dict) -> None:
    """Persist user preferences to local JSON."""
    SETTINGS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2)


def _conv_path(conv_id: str) -> Path:
    return CONVERSATIONS_DIR / f"{conv_id}.json"


def list_conversations() -> list[dict]:
    """Return metadata for all saved conversations, newest first."""
    convs = []
    for path in CONVERSATIONS_DIR.glob("*.json"):
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            convs.append(
                {
                    "id": data.get("id", path.stem),
                    "title": data.get("title", "New Chat"),
                    "updated_at": data.get("updated_at", ""),
                }
            )
        except (OSError, json.JSONDecodeError):
            continue
    convs.sort(key=lambda c: c.get("updated_at", ""), reverse=True)
    return convs


def create_conversation(title: str = "New Chat") -> dict:
    """Create and persist a new empty conversation."""
    conv_id = uuid.uuid4().hex[:10]
    now = datetime.now().isoformat(timespec="seconds")
    data = {
        "id": conv_id,
        "title": title,
        "created_at": now,
        "updated_at": now,
        "messages": [],
    }
    save_conversation(data)
    return data


def load_conversation(conv_id: str) -> dict | None:
    """Load a conversation by ID."""
    path = _conv_path(conv_id)
    if not path.exists():
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return None


def save_conversation(conv: dict) -> None:
    """Save a conversation to disk."""
    conv["updated_at"] = datetime.now().isoformat(timespec="seconds")
    path = _conv_path(conv["id"])
    with open(path, "w", encoding="utf-8") as f:
        json.dump(conv, f, indent=2, ensure_ascii=False)


def rename_conversation(conv_id: str, new_title: str) -> None:
    """Rename an existing conversation."""
    conv = load_conversation(conv_id)
    if conv and new_title.strip():
        conv["title"] = new_title.strip()
        save_conversation(conv)


def delete_conversation(conv_id: str) -> None:
    """Delete a conversation file from disk."""
    path = _conv_path(conv_id)
    if path.exists():
        path.unlink()
