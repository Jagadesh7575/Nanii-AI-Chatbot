"""
Lightweight voice utilities: browser-native Text-to-Speech (zero Python overhead).
"""

import json
import streamlit.components.v1 as components


def render_tts_controls(text: str, key_suffix: str) -> None:
    """Render a compact Speak / Stop button using browser Web Speech API."""
    safe_text = json.dumps(text[:2000])
    html = f"""
    <div style="display:flex;gap:6px;align-items:center;margin-top:2px;">
        <button id="play-{key_suffix}" onclick="
            window.speechSynthesis.cancel();
            const u = new SpeechSynthesisUtterance({safe_text});
            u.rate = 1.0;
            window.speechSynthesis.speak(u);
        " style="
            background:#1e293b;color:#e2e8f0;border:1px solid #334155;
            border-radius:6px;padding:3px 10px;font-size:12px;cursor:pointer;
        ">🔊 Listen</button>
        <button onclick="window.speechSynthesis.cancel();" style="
            background:#1e293b;color:#94a3b8;border:1px solid #334155;
            border-radius:6px;padding:3px 8px;font-size:12px;cursor:pointer;
        ">⏹ Stop</button>
    </div>
    """
    components.html(html, height=34)
