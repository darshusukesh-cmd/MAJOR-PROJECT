"""
Voice Input Module — speech-to-text via microphone
Install: pip install SpeechRecognition PyAudio
"""

def check_dependencies():
    missing = []
    try:
        import speech_recognition
    except ImportError:
        missing.append("SpeechRecognition")
    try:
        import pyaudio
    except ImportError:
        missing.append("PyAudio")
    return missing

def voice_available() -> bool:
    return len(check_dependencies()) == 0

def listen_for_emotion(timeout: int = 5, phrase_limit: int = 10) -> dict:
    missing = check_dependencies()
    if missing:
        return {
            "success": False, "text": "",
            "error": f"Missing: {', '.join(missing)}. pip install {' '.join(missing)}"
        }

    import speech_recognition as sr
    recognizer = sr.Recognizer()
    recognizer.energy_threshold = 300
    recognizer.pause_threshold  = 0.8

    try:
        with sr.Microphone() as source:
            print("🎤 Adjusting for ambient noise...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            print("🎤 Listening... Speak now!")
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)

        print("🔄 Processing speech...")
        text = recognizer.recognize_google(audio)
        print(f"✅ Heard: \"{text}\"")
        return {"success": True, "text": text, "error": None}

    except sr.WaitTimeoutError:
        return {"success": False, "text": "", "error": "No speech detected. Try again."}
    except sr.UnknownValueError:
        return {"success": False, "text": "", "error": "Could not understand audio. Speak clearly."}
    except sr.RequestError as e:
        return {"success": False, "text": "", "error": f"Service error: {e}"}
    except Exception as e:
        return {"success": False, "text": "", "error": f"Unexpected error: {e}"}


if __name__ == "__main__":
    if voice_available():
        result = listen_for_emotion()
        print(result["text"] if result["success"] else result["error"])
    else:
        print("Voice unavailable. pip install SpeechRecognition PyAudio")