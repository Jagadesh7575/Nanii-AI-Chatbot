# 🤖 Nanii AI — Your Personal AI Assistant

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/AI-Google%20Gemini-4285F4?logo=google&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
  <img src="https://img.shields.io/badge/Platform-macOS%20%7C%20Windows%20%7C%20Linux-lightgrey" />
</p>

<p align="center">
  <b>Your Smart Companion, Always Ready.</b>
</p>

---

## 🌟 About Nanii

**Nanii AI** is a personal AI chatbot developed using Python, Streamlit, and Google's Gemini API.

It is designed to provide an intuitive conversational experience through a modern interface, intelligent AI responses, and personalized interactions.

Whether you want to learn something new, solve problems, explore programming, or simply have a conversation, Nanii is ready to assist.

The goal is to build a lightweight, intelligent, and user-friendly personal AI assistant.

---

## ✨ Features

### 🤖 Intelligent AI Conversations
- Google Gemini-powered responses (`gemini-3.5-flash-lite` / `gemini-3.5-flash`).
- Natural-language conversations with streaming output.
- Multi-turn conversation support & context-aware interactions.
- Assistance with programming, learning, research, and general questions.

### 👋 Personalized Welcome Experience
- Automatically welcomes users when a new session starts.
- Time-based greetings (`Good morning!`, `Good afternoon!`, `Good evening!`, `Hello!`).
- Personalized assistant introduction and quick-start prompts.

### 🎨 User Interface & Advanced Features
- Modern dark-themed Streamlit interface.
- Dedicated sidebar with saved conversations (create, switch, rename, delete).
- Document understanding for `.pdf`, `.txt`, `.csv`, `.py`, `.md`, and `.json` files.
- Optional voice input and browser-native Text-to-Speech.
- Markdown chat export and response regeneration.

### 🔐 API Security
- Secure Gemini API key configuration via `.env` and `python-dotenv`.
- API credentials and local conversation data excluded from version control via `.gitignore`.

### ⚡ Performance
- Lightweight Python architecture.
- Designed for smooth performance on MacBook Air M1 (8GB RAM) with minimal memory and CPU overhead.

---

## 🛠️ Setup & Installation (macOS)

```bash
cd /Users/jagadesh/python_chatbot
source venv/bin/activate
pip install -r requirements.txt
```

Add your Gemini API key to `.env`:

```env
GEMINI_API_KEY=YOUR_API_KEY_HERE
```

---

## 🚀 Running Nanii AI

```bash
streamlit run app.py
```
