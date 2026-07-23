"""
Tkinter Desktop GUI — Emotion Music Recommender
Run: python gui_app.py
"""

import tkinter as tk
from tkinter import ttk, messagebox, font
import webbrowser, threading, sys, os
sys.path.insert(0, os.path.dirname(__file__))

from emotion_detector  import detect_emotion
from music_recommender import (get_recommendations, get_all_emotions,
                                EMOTION_EMOJIS, EMOTION_DESCRIPTIONS)

# ── Colour Palette ────────────────────────────────────────────────
BG_DARK    = "#0f0f1a"
BG_CARD    = "#1a1a2e"
BG_INPUT   = "#16213e"
ACCENT     = "#7c3aed"
ACCENT2    = "#a78bfa"
TEXT_WHITE = "#f0f0f0"
TEXT_GRAY  = "#9ca3af"
RED_YT     = "#ff4444"
SUCCESS    = "#10b981"


class EmotionMusicApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🎵 Emotion Music Recommender")
        self.geometry("800x700")
        self.configure(bg=BG_DARK)
        self.resizable(True, True)
        self._setup_fonts()
        self._build_ui()

    def _setup_fonts(self):
        self.f_title   = font.Font(family="Helvetica Neue", size=22, weight="bold")
        self.f_sub     = font.Font(family="Helvetica Neue", size=10)
        self.f_label   = font.Font(family="Helvetica Neue", size=11)
        self.f_btn     = font.Font(family="Helvetica Neue", size=11, weight="bold")
        self.f_song    = font.Font(family="Helvetica Neue", size=11, weight="bold")
        self.f_meta    = font.Font(family="Helvetica Neue", size=9)
        self.f_emotion = font.Font(family="Helvetica Neue", size=14, weight="bold")

    def _build_ui(self):
        # Header
        hdr = tk.Frame(self, bg=BG_DARK)
        hdr.pack(fill="x", padx=30, pady=(20, 5))
        tk.Label(hdr, text="🎵  Emotion Music AI", font=self.f_title,
                 bg=BG_DARK, fg=ACCENT2).pack()
        tk.Label(hdr, text="Tell me how you feel — I'll find your perfect soundtrack",
                 font=self.f_sub, bg=BG_DARK, fg=TEXT_GRAY).pack(pady=(2, 0))
        ttk.Separator(self).pack(fill="x", padx=20, pady=10)

        # Text input
        inp = tk.Frame(self, bg=BG_DARK)
        inp.pack(fill="x", padx=30, pady=5)
        tk.Label(inp, text="How are you feeling right now?",
                 font=self.f_label, bg=BG_DARK, fg=TEXT_WHITE).pack(anchor="w")

        self.text_input = tk.Text(
            inp, height=4, bg=BG_INPUT, fg=TEXT_WHITE,
            insertbackground=TEXT_WHITE, font=self.f_label,
            relief="flat", padx=10, pady=8, wrap="word",
            highlightthickness=1, highlightcolor=ACCENT, highlightbackground="#333"
        )
        self.text_input.pack(fill="x", pady=(5, 0))
        placeholder = "e.g. I'm so excited and happy today! Everything feels amazing!"
        self.text_input.insert("1.0", placeholder)
        self.text_input.bind("<FocusIn>", lambda e: self._clear_ph(placeholder))

        # Buttons
        btns = tk.Frame(self, bg=BG_DARK)
        btns.pack(fill="x", padx=30, pady=10)

        tk.Button(btns, text="🎵  Analyse & Recommend", font=self.f_btn,
                  bg=ACCENT, fg="white", activebackground=ACCENT2,
                  relief="flat", padx=20, pady=8, cursor="hand2",
                  command=self._analyse).pack(side="left", padx=(0, 10))

        tk.Button(btns, text="🎤  Voice Input", font=self.f_btn,
                  bg=BG_CARD, fg=TEXT_WHITE, activebackground="#333",
                  relief="flat", padx=20, pady=8, cursor="hand2",
                  command=self._voice_input).pack(side="left", padx=(0, 10))

        tk.Button(btns, text="⟳  Clear", font=self.f_btn,
                  bg=BG_CARD, fg=TEXT_GRAY, activebackground="#333",
                  relief="flat", padx=15, pady=8, cursor="hand2",
                  command=self._clear).pack(side="left")

        # Quick mood buttons
        qf = tk.Frame(self, bg=BG_DARK)
        qf.pack(fill="x", padx=30, pady=(0, 5))
        tk.Label(qf, text="Quick mood:", font=self.f_meta,
                 bg=BG_DARK, fg=TEXT_GRAY).pack(side="left", padx=(0, 8))
        for e in get_all_emotions():
            em = EMOTION_EMOJIS.get(e, "🎵")
            tk.Button(qf, text=em, font=self.f_meta, bg=BG_CARD, fg=TEXT_WHITE,
                      relief="flat", padx=6, pady=3, cursor="hand2",
                      command=lambda x=e: self._quick(x)).pack(side="left", padx=2)

        ttk.Separator(self).pack(fill="x", padx=20, pady=5)

        self.status = tk.Label(self, text="Enter text above and click Analyse",
                               font=self.f_sub, bg=BG_DARK, fg=TEXT_GRAY)
        self.status.pack(pady=4)

        # Scrollable results
        rc = tk.Frame(self, bg=BG_DARK)
        rc.pack(fill="both", expand=True, padx=20, pady=5)

        canvas = tk.Canvas(rc, bg=BG_DARK, highlightthickness=0)
        sb = ttk.Scrollbar(rc, orient="vertical", command=canvas.yview)
        self.results = tk.Frame(canvas, bg=BG_DARK)
        self.results.bind("<Configure>",
                          lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=self.results, anchor="nw")
        canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")

    # ── Helpers ──────────────────────────────────────────────────
    def _clear_ph(self, ph):
        if self.text_input.get("1.0", "end-1c") == ph:
            self.text_input.delete("1.0", "end")

    def _clear(self):
        for w in self.results.winfo_children():
            w.destroy()
        self.text_input.delete("1.0", "end")
        self.status.config(text="Enter text above and click Analyse", fg=TEXT_GRAY)

    def _quick(self, emotion):
        self._render(emotion, get_recommendations(emotion, 3))

    def _analyse(self):
        text = self.text_input.get("1.0", "end-1c").strip()
        if not text:
            messagebox.showwarning("Input needed", "Please enter how you're feeling.")
            return
        self._run(text)

    def _voice_input(self):
        self.status.config(text="🎤 Listening... speak now!", fg=ACCENT2)
        self.update()

        def run():
            try:
                from voice_input import listen_for_emotion, voice_available
                if not voice_available():
                    self.status.config(text="⚠️ pip install SpeechRecognition PyAudio", fg=RED_YT)
                    return
                res = listen_for_emotion()
                if res["success"]:
                    self.text_input.delete("1.0", "end")
                    self.text_input.insert("1.0", res["text"])
                    self._run(res["text"])
                else:
                    self.status.config(text=f"❌ {res['error']}", fg=RED_YT)
            except Exception as ex:
                self.status.config(text=f"Error: {ex}", fg=RED_YT)

        threading.Thread(target=run, daemon=True).start()

    def _run(self, text):
        self.status.config(text="🔍 Analysing...", fg=ACCENT2)
        self.update()

        def run():
            r = detect_emotion(text)
            songs = get_recommendations(r["primary_emotion"], 3)
            self.after(0, lambda: self._render(r["primary_emotion"], songs, r))

        threading.Thread(target=run, daemon=True).start()

    def _render(self, emotion, songs, result=None):
        for w in self.results.winfo_children():
            w.destroy()

        emoji = EMOTION_EMOJIS.get(emotion, "🎵")
        self.status.config(text="✅ Done!", fg=SUCCESS)

        # Emotion banner
        banner = tk.Frame(self.results, bg=BG_CARD, padx=16, pady=12)
        banner.pack(fill="x", padx=5, pady=(5, 10))
        tk.Label(banner, text=f"{emoji}  {emotion.upper()}",
                 font=self.f_emotion, bg=BG_CARD, fg=ACCENT2).pack(anchor="w")
        tk.Label(banner, text=EMOTION_DESCRIPTIONS.get(emotion, ""),
                 font=self.f_meta, bg=BG_CARD, fg=TEXT_GRAY,
                 wraplength=620, justify="left").pack(anchor="w")

        if result:
            mf = tk.Frame(banner, bg=BG_CARD)
            mf.pack(anchor="w", pady=(6, 0))
            for lbl, val in [("Confidence", f"{result['confidence']}%"),
                              ("Sentiment",  f"{result['sentiment_polarity']:+.2f}"),
                              ("Subjectivity", f"{result['sentiment_subjectivity']:.2f}")]:
                m = tk.Frame(mf, bg="#252540", padx=10, pady=5)
                m.pack(side="left", padx=(0, 8))
                tk.Label(m, text=lbl, font=self.f_meta, bg="#252540", fg=TEXT_GRAY).pack()
                tk.Label(m, text=val, font=self.f_song, bg="#252540", fg=TEXT_WHITE).pack()

        # Song cards
        tk.Label(self.results, text="🎵  Recommended Songs",
                 font=self.f_label, bg=BG_DARK, fg=TEXT_WHITE).pack(anchor="w", padx=10, pady=(5, 3))

        for i, song in enumerate(songs, 1):
            card = tk.Frame(self.results, bg=BG_CARD, padx=14, pady=10)
            card.pack(fill="x", padx=5, pady=4)

            row = tk.Frame(card, bg=BG_CARD)
            row.pack(fill="x")
            tk.Label(row, text=f"#{i}  {song['title']}",
                     font=self.f_song, bg=BG_CARD, fg=TEXT_WHITE).pack(side="left")
            tk.Button(row, text="▶ YouTube", font=self.f_meta,
                      bg=RED_YT, fg="white", relief="flat",
                      padx=8, pady=2, cursor="hand2",
                      command=lambda u=song["youtube_url"]: webbrowser.open(u)
                      ).pack(side="right")

            tk.Label(card, text=f"🎸 {song['genre']}  |  {' • '.join(song['mood_tags'])}",
                     font=self.f_meta, bg=BG_CARD, fg=TEXT_GRAY).pack(anchor="w", pady=(4, 0))


def launch_gui():
    app = EmotionMusicApp()
    app.mainloop()


if __name__ == "__main__":
    launch_gui()