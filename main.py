"""
🎵 Emotion-Based Music Recommendation System — CLI
Run:  python main.py           → interactive
      python main.py --demo    → quick demo
      python main.py --gui     → Tkinter GUI
      python main.py --web     → Streamlit web app
"""

import sys
import webbrowser
from emotion_detector  import detect_emotion
from music_recommender import (get_recommendations, get_all_emotions,
                                EMOTION_EMOJIS, EMOTION_DESCRIPTIONS)

BANNER = """
╔══════════════════════════════════════════════════════════╗
║     🎵  EMOTION-BASED MUSIC RECOMMENDATION SYSTEM  🎵    ║
║          Detect your mood. Discover your music.          ║
╚══════════════════════════════════════════════════════════╝
"""

def print_result(emotion_result: dict, songs: list):
    emotion     = emotion_result["primary_emotion"]
    emoji       = EMOTION_EMOJIS.get(emotion, "🎵")
    description = EMOTION_DESCRIPTIONS.get(emotion, "")

    print("\n" + "─" * 60)
    print(f"\n  {emoji}  Detected Emotion : {emotion.upper()}")
    print(f"  📊 Confidence     : {emotion_result['confidence']}%")
    print(f"  💬 {description}")
    print(f"\n  Sentiment Polarity   : {emotion_result['sentiment_polarity']:+.3f}")
    print(f"  Sentiment Subjectivity: {emotion_result['sentiment_subjectivity']:.3f}")

    if len(emotion_result["top_emotions"]) > 1:
        others = emotion_result["top_emotions"][1:3]
        print("  🔍 Secondary emotions: " +
              ", ".join(f"{e} ({s:.0f}%)" for e, s in others))

    print("\n" + "─" * 60)
    print("\n  🎵 RECOMMENDED SONGS:\n")
    for i, song in enumerate(songs, 1):
        print(f"  {i}. 🎵 {song['title']}")
        print(f"     Genre : {song['genre']}")
        print(f"     Tags  : {' • '.join(song['mood_tags'])}")
        print(f"     ▶  {song['youtube_url']}\n")

def interactive_mode():
    print(BANNER)
    print("  Type how you're feeling. Commands: 'voice' | 'all' | 'quit'\n")

    while True:
        print("─" * 60)
        user_input = input("\n  💭 How are you feeling? > ").strip()
        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit", "q"):
            print("\n  Thanks! 🎵 Goodbye!\n")
            break

        if user_input.lower() == "all":
            for e in get_all_emotions():
                print(f"  {EMOTION_EMOJIS.get(e,'•')}  {e}")
            continue

        if user_input.lower() == "voice":
            from voice_input import listen_for_emotion, voice_available
            if not voice_available():
                print("  ⚠️  pip install SpeechRecognition PyAudio")
                continue
            result = listen_for_emotion()
            if result["success"]:
                user_input = result["text"]
                print(f'\n  🎤 Transcribed: "{user_input}"')
            else:
                print(f"  ❌ {result['error']}")
                continue

        print("\n  🔍 Analysing...")
        emotion_result = detect_emotion(user_input)
        songs = get_recommendations(emotion_result["primary_emotion"], count=3)
        print_result(emotion_result, songs)

        choice = input("  ▶  Open a song in browser? (1 / 2 / 3 / n): ").strip()
        if choice in ("1", "2", "3"):
            idx = int(choice) - 1
            if idx < len(songs):
                webbrowser.open(songs[idx]["youtube_url"])
                print(f"  🌐 Opening: {songs[idx]['title']}")

def demo_mode():
    print(BANNER)
    print("  DEMO MODE\n")
    samples = [
        "I'm so happy today! Everything is going great!",
        "Feeling really sad and lonely tonight.",
        "I'm frustrated and angry with this situation!",
        "Super pumped for my gym session today!",
        "Missing the good old days with my old friends.",
    ]
    for text in samples:
        r = detect_emotion(text)
        e = r["primary_emotion"]
        songs = get_recommendations(e, 2)
        print(f'  Input   : "{text}"')
        print(f'  Emotion : {EMOTION_EMOJIS[e]} {e.upper()} ({r["confidence"]}%)')
        for s in songs:
            print(f'  ▶ {s["title"]}  |  {s["youtube_url"]}')
        print()

def launch_gui():
    from gui_app import launch_gui as _launch
    _launch()

def launch_web():
    import subprocess, os
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "streamlit_app.py")
    print("  🌐 Starting Streamlit at http://localhost:8501")
    subprocess.run([sys.executable, "-m", "streamlit", "run", path])

if __name__ == "__main__":
    args = sys.argv[1:]
    if "--demo" in args:   demo_mode()
    elif "--gui"  in args: launch_gui()
    elif "--web"  in args: launch_web()
    else:                  interactive_mode()