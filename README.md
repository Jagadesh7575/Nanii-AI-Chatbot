# Python Chatbot

An intelligent, multi-turn AI chatbot built with **Python**, **Streamlit**, and the **Google Gemini API** (`google-genai` SDK).

---

## Project Objectives

- Build a clean, beginner-friendly conversational AI application in Python.
- Integrate the official Google GenAI Python SDK (`google-genai`) using a Gemini Flash model (`gemini-3.5-flash-lite`).
- Maintain multi-turn conversation context using Streamlit session state.
- Securely manage the `GEMINI_API_KEY` using `.env` and `python-dotenv`.
- Provide a modern, responsive web interface with clear error handling and validation.

---

## Technology Stack

- **Language:** Python 3.10+ (tested on Python 3.14.2 on macOS)
- **AI Engine:** Google Gemini API (`gemini-3.5-flash-lite`)
- **AI SDK:** `google-genai`
- **Frontend:** `streamlit`
- **Environment Management:** `python-dotenv`

---

## Project Structure

```text
python_chatbot/
│
├── venv/               # Python virtual environment
├── app.py              # Main Streamlit chatbot application
├── .env                # Local environment variables (excluded from Git)
├── .gitignore          # Git ignore rules
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

---

## Setup & Installation (macOS)

### 1. Prerequisites

- Python 3.10 or higher installed on macOS
- A Google Gemini API key from [Google AI Studio](https://aistudio.google.com/)

### 2. Navigate to the Project Folder

```bash
cd /Users/jagadesh/python_chatbot
```

### 3. Create and Activate the Virtual Environment

If `venv` does not already exist:

```bash
python3 -m venv venv
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API Key

Create or edit the `.env` file in the project root and add your API key:

```env
GEMINI_API_KEY=YOUR_API_KEY_HERE
```

> **Security Note:** Never commit `.env` to version control or hardcode your API key in `app.py`. The `.gitignore` file is configured to exclude `.env` automatically.

---

## Running the Chatbot

With the virtual environment activated, run:

```bash
streamlit run app.py
```

Streamlit will start a local server and open the chatbot in your default web browser (usually at `http://localhost:8501`).

---

## Features & Functionality

- **Multi-turn Conversations:** Remembers previous messages in the current session so you can ask follow-up questions naturally.
- **Welcome Screen:** Displays a clean introduction and example prompts when starting a new chat.
- **Chat Reset:** Click **Reset Chat** in the sidebar to clear the conversation history and start fresh.
- **Loading Indicator:** Shows a spinner while Gemini generates a response.
- **Input Validation:** Prevents sending empty or whitespace-only messages.
- **API Key Detection:** Checks for `GEMINI_API_KEY` on startup and shows setup instructions if it is missing.
- **Graceful Error Handling:** Catches API and network errors and displays clear messages without crashing.

---

## Common Errors & Solutions

| Error / Issue | Cause | Solution |
| --- | --- | --- |
| **API Key: Missing** in sidebar | `.env` is missing, empty, or still set to `YOUR_API_KEY_HERE`. | Add your real key to `.env` as `GEMINI_API_KEY=...` and refresh the app. |
| `ModuleNotFoundError: No module named 'google'` | Virtual environment is not activated or dependencies are not installed. | Run `source venv/bin/activate` and `pip install -r requirements.txt`. |
| `Gemini API error` / `403` / `401` | Invalid or expired API key, or Gemini API not enabled. | Verify your key in Google AI Studio and update `.env`. |
| `streamlit: command not found` | `venv` is not activated. | Run `source venv/bin/activate` or `./venv/bin/streamlit run app.py`. |
# Chatbot
