"""
Streamlit Web App — Emotion Music Recommender
Run: streamlit run streamlit_app.py
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from emotion_detector  import detect_emotion
from music_recommender import (get_recommendations, get_all_emotions,
                                EMOTION_EMOJIS, EMOTION_DESCRIPTIONS, MUSIC_DATABASE)

st.set_page_config(page_title="Emotion Music Recommender", page_icon="🎵", layout="centered")

st.markdown("""
<style>
.main-title{text-align:center;font-size:2.4rem;font-weight:800;
  background:linear-gradient(135deg,#667eea,#764ba2);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;}
.subtitle{text-align:center;color:#888;font-size:1rem;margin-bottom:1.5rem;}
.song-card{background:#1e1e2e;border:1px solid #333;border-radius:12px;
  padding:1rem 1.4rem;margin-bottom:.9rem;}
.song-title{font-size:1.05rem;font-weight:700;color:#e2e2e2;}
.song-meta{color:#aaa;font-size:.85rem;margin-top:4px;}
.yt-btn{display:inline-block;margin-top:.5rem;padding:.3rem .9rem;
  background:#ff0000;color:white!important;border-radius:6px;
  font-size:.82rem;font-weight:600;text-decoration:none!important;}
.emotion-tag{display:inline-block;padding:.3rem 1rem;border-radius:20px;
  background:linear-gradient(135deg,#667eea,#764ba2);color:white;
  font-weight:700;font-size:1rem;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🎵 Emotion Music AI</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Tell me how you feel — I\'ll find your perfect soundtrack</div>',
            unsafe_allow_html=True)

# Input
col1, col2 = st.columns([3, 1])
with col1:
    user_text = st.text_area("How are you feeling right now?",
        placeholder="e.g. I'm feeling so happy and excited today!",
        height=100, key="emotion_input")
with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    num_songs = st.selectbox("Songs", [3, 4, 5], index=0)
    analyse_btn = st.button("🎵 Find Music", use_container_width=True, type="primary")

# Quick moods
st.markdown("**Quick mood:**")
qcols = st.columns(8)
selected_quick = None
for i, emotion in enumerate(get_all_emotions()):
    with qcols[i]:
        if st.button(EMOTION_EMOJIS.get(emotion, "🎵"),
                     key=f"q_{emotion}", help=emotion.title(),
                     use_container_width=True):
            selected_quick = emotion

st.markdown("---")


def show_results(emotion, result=None):
    emoji = EMOTION_EMOJIS.get(emotion, "🎵")
    songs = get_recommendations(emotion, num_songs)

    st.markdown(f"### {emoji} Detected Emotion")
    st.markdown(f'<span class="emotion-tag">{emoji} {emotion.upper()}</span>',
                unsafe_allow_html=True)
    st.caption(EMOTION_DESCRIPTIONS.get(emotion, ""))

    if result:
        c1, c2, c3 = st.columns(3)
        c1.metric("Confidence",   f"{result['confidence']}%")
        c2.metric("Sentiment",    f"{result['sentiment_polarity']:+.2f}")
        c3.metric("Subjectivity", f"{result['sentiment_subjectivity']:.2f}")

    st.markdown("---")
    st.markdown("### 🎵 Your Playlist")

    for i, song in enumerate(songs, 1):
        st.markdown(f"""
        <div class="song-card">
          <div class="song-title">#{i} &nbsp; {song['title']}</div>
          <div class="song-meta">🎸 {song['genre']} &nbsp;|&nbsp; {' • '.join(song['mood_tags'])}</div>
          <a class="yt-btn" href="{song['youtube_url']}" target="_blank">▶ Play on YouTube</a>
        </div>""", unsafe_allow_html=True)

    st.success(f"✅ {len(songs)} songs recommended for your **{emotion}** mood!")

    with st.expander("🔍 Explore other moods"):
        others = [e for e in get_all_emotions() if e != emotion]
        cols = st.columns(4)
        for i, e in enumerate(others):
            with cols[i % 4]:
                if st.button(f"{EMOTION_EMOJIS.get(e,'🎵')} {e.title()}",
                             key=f"exp_{e}", use_container_width=True):
                    st.session_state["override"] = e
                    st.rerun()


# Run
if "override" in st.session_state:
    show_results(st.session_state.pop("override"))
elif selected_quick:
    show_results(selected_quick)
elif analyse_btn and user_text.strip():
    with st.spinner("🔍 Analysing your emotion..."):
        result = detect_emotion(user_text)
    show_results(result["primary_emotion"], result)
elif analyse_btn:
    st.warning("⚠️ Please enter some text first!")

# Sidebar
with st.sidebar:
    st.markdown("### 📖 How It Works")
    st.markdown("""
1. **Type** how you're feeling
2. **NLP** detects your emotion (keyword matching + TextBlob sentiment)
3. **Songs** curated for 8 moods
4. **Click** YouTube links to listen

**Supported Moods:**
    """)
    for e in get_all_emotions():
        st.markdown(f"- {EMOTION_EMOJIS.get(e,'•')} **{e.title()}**")
    st.markdown("---")
    total = sum(len(v) for v in MUSIC_DATABASE.values())
    st.metric("Total Songs", total)
    st.metric("Emotion Categories", len(get_all_emotions()))