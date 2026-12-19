"""
Google Gemini API integration using the official google-genai SDK.
Supports streaming responses, multi-turn context, file context, and audio transcription.
"""

from typing import Generator
from google import genai
from google.genai import types
from google.genai.errors import APIError
from config import RESPONSE_STYLES


def build_system_instruction(bot_name: str, style_key: str) -> str:
    """Build a tailored system instruction from user preferences."""
    style_desc = RESPONSE_STYLES.get(style_key, RESPONSE_STYLES["Balanced"])
    return (
        f"You are {bot_name}, an intelligent, helpful, and friendly personal AI assistant. "
        f"{style_desc} "
        "Support programming, mathematics, science, technology, research, and everyday tasks. "
        "Use clear Markdown formatting and syntax-highlighted code blocks when appropriate. "
        "Maintain context from the conversation history and avoid unnecessary repetition."
    )


def build_chat_history(messages: list[dict]) -> list[types.Content]:
    """Convert stored session messages into Google GenAI Content objects."""
    history: list[types.Content] = []
    for msg in messages:
        role = "user" if msg.get("role") == "user" else "model"
        text = msg.get("content", "")
        if text:
            history.append(
                types.Content(
                    role=role,
                    parts=[types.Part.from_text(text=text)],
                )
            )
    return history


def stream_response(
    api_key: str,
    model: str,
    messages: list[dict],
    prompt: str,
    bot_name: str = "Nanii",
    style_key: str = "Balanced",
    temperature: float = 0.7,
    file_context: str = "",
) -> Generator[str, None, None]:
    """Stream a Gemini response chunk by chunk for fast UI rendering."""
    client = genai.Client(api_key=api_key)
    history = build_chat_history(messages)
    system_instruction = build_system_instruction(bot_name, style_key)

    full_prompt = prompt
    if file_context:
        full_prompt = (
            f"Attached file context:\n```\n{file_context}\n```\n\n"
            f"User question: {prompt}"
        )

    chat = client.chats.create(
        model=model,
        history=history,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=temperature,
        ),
    )

    for chunk in chat.send_message_stream(full_prompt):
        if chunk.text:
            yield chunk.text


def transcribe_audio(api_key: str, model: str, audio_bytes: bytes) -> str:
    """Transcribe recorded WAV audio using Gemini's multimodal capability."""
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=model,
        contents=[
            types.Part.from_bytes(data=audio_bytes, mime_type="audio/wav"),
            "Transcribe this audio accurately. Return only the spoken text, nothing else.",
        ],
    )
    return (response.text or "").strip()


def format_api_error(err: Exception) -> str:
    """Return a clear, user-friendly error message without exposing secrets."""
    if isinstance(err, APIError):
        code = getattr(err, "code", None)
        if code in (401, 403):
            return "Authentication failed. Please check that your `GEMINI_API_KEY` in `.env` is valid."
        if code == 429:
            return "Rate limit or quota exceeded. Please wait a moment and try again."
        if code == 404:
            return "The selected Gemini model is unavailable. Try switching models in the sidebar."
        return f"Gemini API error ({code}): {err.message or 'Request failed.'}"
    return "Network or unexpected error while contacting Gemini. Please check your connection and try again."
