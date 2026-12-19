"""
Helper utilities for time-based greetings, timestamps, and formatting.
"""

from datetime import datetime


def get_time_greeting(user_name: str = "") -> str:
    """Return a time-appropriate greeting based on the current local hour."""
    hour = datetime.now().hour
    if 5 <= hour < 12:
        base = "Good morning!"
    elif 12 <= hour < 17:
        base = "Good afternoon!"
    elif 17 <= hour < 22:
        base = "Good evening!"
    else:
        base = "Hello!"

    name = user_name.strip()
    if name:
        return f"{base[:-1]}, {name}!"
    return base


def current_timestamp() -> str:
    """Return a formatted local timestamp (e.g., 11:30 PM)."""
    return datetime.now().strftime("%I:%M %p").lstrip("0")


def export_chat_markdown(title: str, messages: list[dict]) -> str:
    """Convert a conversation into a clean Markdown document for export."""
    lines = [f"# {title}", ""]
    for msg in messages:
        role = "You" if msg.get("role") == "user" else "Assistant"
        ts = msg.get("timestamp", "")
        ts_str = f" ({ts})" if ts else ""
        lines.append(f"### {role}{ts_str}")
        lines.append(msg.get("content", ""))
        lines.append("")
    return "\n".join(lines)
