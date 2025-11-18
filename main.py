import openai
import sounddevice as sd
import scipy.io.wavfile as wav
import numpy as np
import os
import platform

# ----------------- Configuration -----------------
# Voice selection (can change globally)
VOICE_NAME = "fable"

# Threshold for detecting actual speech (ignore background noise)
SPEECH_THRESHOLD = 500  # adjust based on mic sensitivity

# Load OpenAI API key from environment
openai.api_key = os.getenv("OPENAI_API_KEY")

# ----------------- Audio Recording -----------------
def record_audio(duration=5, fs=16000):
    print("🎙️ Recording...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    print("Done!")
    return audio, fs

def save_audio(audio, fs, filename="input.wav"):
    wav.write(filename, fs, (audio * 32767).astype(np.int16))

def is_speech(audio, threshold=SPEECH_THRESHOLD):
    """Returns True if audio amplitude is above threshold."""
    return np.max(np.abs(audio)) > threshold

# ----------------- Transcription (Local Whisper) -----------------
def transcribe_audio_local():
    try:
        import whisper
    except ImportError:
        raise ImportError("Please install Whisper: pip install git+https://github.com/openai/whisper.git")
    model = whisper.load_model("base")
    result = model.transcribe("input.wav")
    text = result["text"].strip()
    if text:
        print("🧍 You said:", text)
    return text

# ----------------- GPT Response -----------------
SYSTEM_PROMPT = """
You are EchoMask, a friendly AI assistant guiding patients during radiation therapy.
Answer concisely. Each response should be short enough to speak in about 10 seconds without cutting off a sentence.
"""

def generate_response(user_text):
    print("🤖 Generating response...")
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text}
        ],
        max_tokens=80
    )
    answer = response.choices[0].message.content
    print("🤖 AI:", answer)
    return answer

# ----------------- Text-to-Speech -----------------
def speak_text(text, filename="response.mp3"):
    print("🔊 Generating speech...")
    speech = openai.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice=VOICE_NAME,
        input=text
    )
    with open(filename, "wb") as f:
        f.write(speech.read())
    print(f"💾 Saved {filename}")

# ----------------- Audio Playback -----------------
def autoplay_audio(filename):
    system = platform.system()
    if system == "Darwin":  # macOS
        os.system(f"afplay {filename}")
    elif system == "Windows":
        os.system(f"start {filename}")
    elif system == "Linux":
        os.system(f"mpg123 {filename}")  # install mpg123
    else:
        print(f"Play {filename} manually!")

# ----------------- Welcome Message -----------------
def welcome_message():
    text = "Welcome! As you're watching the video, if you have any questions please ask."
    print("🔊 Welcome:", text)
    speak_text(text, filename="welcome.mp3")
    autoplay_audio("welcome.mp3")

# ----------------- Main Loop -----------------
if __name__ == "__main__":
    # 1️⃣ Play welcome message
    welcome_message()

    # 2️⃣ Conversation loop
    while True:
        try:
            audio, fs = record_audio()
            save_audio(audio, fs)

            # Check if audio contains speech
            if not is_speech(audio):
                print("🤐 No speech detected. Listening again...")
                continue

            # Transcribe user speech
            user_text = transcribe_audio_local()
            if not user_text:
                print("🤐 Silence detected. Listening again...")
                continue

            # Exit command
            if user_text.lower() in ["quit", "exit", "stop"]:
                print("👋 Exiting EchoMask")
                break

            # Generate GPT response
            answer = generate_response(user_text)

            # TTS and autoplay
            speak_text(answer)
            autoplay_audio("response.mp3")

        except KeyboardInterrupt:
            print("\n👋 Exiting EchoMask")
            break
        except Exception as e:
            print("❌ Error:", e)
            print("Continuing...")
