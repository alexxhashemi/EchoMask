Got it! Here's a **clean, concise GitHub-ready README** version based on your preferences:

---

# EchoMask

AI-powered voice interface designed to support patients undergoing radiation treatment while wearing immobilization masks.

---

## 💡 What is EchoMask?

EchoMask allows users to speak naturally to an AI assistant, which:

* Transcribes speech using **local Whisper** or **OpenAI Whisper API**
* Interprets intent using **GPT-4o-mini**
* Responds in a **friendly, calm female voice (`fable`)**
* Plays audio automatically, creating a **hands-free experience**
* Ignores silence and background noise, only responding to **human speech near the microphone**

Perfect for users physically constrained inside a radiation mask.

---

## 🧠 Core Pipeline

```
Speech → VAD / Silence Detection → Whisper (STT) → GPT → TTS → Audio Output (Autoplay)
```

---

## 🚀 Tech Stack

* Python + Conda
* Whisper (local or OpenAI API)
* GPT-4o-mini (OpenAI)
* Text-to-Speech (`gpt-4o-mini-tts`)
* FFmpeg (optional, for audio conversions)
* SoundDevice (audio recording)
* NumPy, SciPy

---

## 🎛️ Features

* Welcome message at startup
* Automatic playback of AI responses
* Short GPT answers (~10 sec) for smooth dialogue
* Voice selection configurable via `VOICE_NAME`
* Silence / background noise detection

---

## 🛠️ Installation

```bash
conda env create -f environment.yml
conda activate echomask
export OPENAI_API_KEY="your_key"
pip install git+https://github.com/openai/whisper.git  # if using local Whisper
```

---
