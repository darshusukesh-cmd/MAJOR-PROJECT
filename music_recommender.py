"""
Music Recommendation Database — YouTube links organised by emotion
"""

MUSIC_DATABASE = {
    "happy": [
        {"title": "Happy - Pharrell Williams",            "artist": "Pharrell Williams",     "youtube_url": "https://www.youtube.com/watch?v=ZbZSe6N_BXs", "mood_tags": ["upbeat","feel-good","dance"],      "genre": "Pop"},
        {"title": "Can't Stop the Feeling - J.Timberlake","artist": "Justin Timberlake",     "youtube_url": "https://www.youtube.com/watch?v=ru0K8uYEZWw", "mood_tags": ["dance","joyful","energetic"],      "genre": "Pop"},
        {"title": "Good as Hell - Lizzo",                 "artist": "Lizzo",                 "youtube_url": "https://www.youtube.com/watch?v=SmbmeOgWsqE", "mood_tags": ["empowering","upbeat","fun"],       "genre": "Pop/R&B"},
        {"title": "Walking on Sunshine",                  "artist": "Katrina & The Waves",   "youtube_url": "https://www.youtube.com/watch?v=iPUmE-tne5U", "mood_tags": ["classic","joyful","sunny"],        "genre": "Pop Rock"},
        {"title": "Uptown Funk - Bruno Mars",             "artist": "Bruno Mars",            "youtube_url": "https://www.youtube.com/watch?v=OPf0YbXqDm0", "mood_tags": ["funk","dance","groovy"],           "genre": "Funk/Pop"},
    ],
    "sad": [
        {"title": "Someone Like You - Adele",             "artist": "Adele",                 "youtube_url": "https://www.youtube.com/watch?v=hLQl3WQQoQ0", "mood_tags": ["heartbreak","emotional","soulful"],"genre": "Soul/Pop"},
        {"title": "The Night We Met - Lord Huron",        "artist": "Lord Huron",            "youtube_url": "https://www.youtube.com/watch?v=KtlgYxa6BMU", "mood_tags": ["melancholy","longing","indie"],    "genre": "Indie Folk"},
        {"title": "Fix You - Coldplay",                   "artist": "Coldplay",              "youtube_url": "https://www.youtube.com/watch?v=k4V3Mo61fJM", "mood_tags": ["comforting","hopeful","emotional"],"genre": "Alternative Rock"},
        {"title": "The Sound of Silence",                 "artist": "Simon & Garfunkel",     "youtube_url": "https://www.youtube.com/watch?v=4fWyzwo1xg0", "mood_tags": ["classic","introspective","folk"],  "genre": "Folk Rock"},
        {"title": "Skinny Love - Bon Iver",               "artist": "Bon Iver",              "youtube_url": "https://www.youtube.com/watch?v=ssdgFoHLwnk", "mood_tags": ["raw","indie","heartfelt"],         "genre": "Indie Folk"},
    ],
    "angry": [
        {"title": "HUMBLE. - Kendrick Lamar",             "artist": "Kendrick Lamar",        "youtube_url": "https://www.youtube.com/watch?v=tvTRZJ-4EyI", "mood_tags": ["powerful","intense","rap"],        "genre": "Hip-Hop"},
        {"title": "Break Stuff - Limp Bizkit",            "artist": "Limp Bizkit",           "youtube_url": "https://www.youtube.com/watch?v=ZpUYjpKg9KY", "mood_tags": ["aggressive","release","rock"],     "genre": "Nu-Metal"},
        {"title": "Killing in the Name - RATM",           "artist": "Rage Against the Machine","youtube_url":"https://www.youtube.com/watch?v=bWXazVhlyxQ","mood_tags": ["rebellious","intense","metal"],    "genre": "Funk Metal"},
        {"title": "Given Up - Linkin Park",               "artist": "Linkin Park",           "youtube_url": "https://www.youtube.com/watch?v=0xyxtzD54rM", "mood_tags": ["intense","cathartic","rock"],      "genre": "Alternative Metal"},
        {"title": "Till I Collapse - Eminem",             "artist": "Eminem",                "youtube_url": "https://www.youtube.com/watch?v=ytQ5CYE1VZw", "mood_tags": ["powerful","motivational","intense"],"genre": "Hip-Hop"},
    ],
    "fearful": [
        {"title": "Breathe (2 AM) - Anna Nalick",         "artist": "Anna Nalick",           "youtube_url": "https://www.youtube.com/watch?v=0bAkQGg8CfM", "mood_tags": ["calming","reassuring","soft"],     "genre": "Pop/Folk"},
        {"title": "Keep Your Head Up - Ben Howard",       "artist": "Ben Howard",            "youtube_url": "https://www.youtube.com/watch?v=MHwPhADQoYc", "mood_tags": ["hopeful","gentle","reassuring"],   "genre": "Indie Folk"},
        {"title": "Shake It Out - Florence + The Machine","artist": "Florence + The Machine","youtube_url": "https://www.youtube.com/watch?v=wiYTNFRbvqA", "mood_tags": ["empowering","release","anthemic"],  "genre": "Indie Rock"},
        {"title": "Brave - Sara Bareilles",               "artist": "Sara Bareilles",        "youtube_url": "https://www.youtube.com/watch?v=QUQsqBqxoR4", "mood_tags": ["courageous","uplifting","pop"],    "genre": "Pop"},
        {"title": "You'll Never Walk Alone",              "artist": "Gerry & The Pacemakers","youtube_url": "https://www.youtube.com/watch?v=PGFCFNkMbYU", "mood_tags": ["comforting","classic","hopeful"],  "genre": "Classic Pop"},
    ],
    "relaxed": [
        {"title": "Weightless - Marconi Union",           "artist": "Marconi Union",         "youtube_url": "https://www.youtube.com/watch?v=UfcAVejslrU", "mood_tags": ["ambient","calming","stress-relief"],"genre": "Ambient"},
        {"title": "Clair de Lune - Debussy",              "artist": "Claude Debussy",        "youtube_url": "https://www.youtube.com/watch?v=CvFH_6DNRCY", "mood_tags": ["classical","peaceful","piano"],    "genre": "Classical"},
        {"title": "Banana Pancakes - Jack Johnson",       "artist": "Jack Johnson",          "youtube_url": "https://www.youtube.com/watch?v=OQdHf1nCHcc", "mood_tags": ["acoustic","lazy","sunny"],         "genre": "Acoustic Pop"},
        {"title": "Here Comes the Sun - The Beatles",     "artist": "The Beatles",           "youtube_url": "https://www.youtube.com/watch?v=KQetemT1sWc", "mood_tags": ["classic","optimistic","gentle"],   "genre": "Classic Rock"},
        {"title": "Gravity - John Mayer",                 "artist": "John Mayer",            "youtube_url": "https://www.youtube.com/watch?v=a_426RiwSO0", "mood_tags": ["mellow","blues","smooth"],         "genre": "Blues Rock"},
    ],
    "energetic": [
        {"title": "Eye of the Tiger - Survivor",          "artist": "Survivor",              "youtube_url": "https://www.youtube.com/watch?v=btPJPFnesV4", "mood_tags": ["workout","classic","motivational"], "genre": "Rock"},
        {"title": "Lose Yourself - Eminem",               "artist": "Eminem",                "youtube_url": "https://www.youtube.com/watch?v=_Yhyp-_hX2s", "mood_tags": ["motivational","intense","rap"],    "genre": "Hip-Hop"},
        {"title": "Stronger - Kanye West",                "artist": "Kanye West",            "youtube_url": "https://www.youtube.com/watch?v=PsO6ZnUZI0g", "mood_tags": ["gym","hype","electronic"],         "genre": "Hip-Hop/Electronic"},
        {"title": "Run the World - Beyonce",              "artist": "Beyonce",               "youtube_url": "https://www.youtube.com/watch?v=VBmMU3iwe04", "mood_tags": ["powerful","dance","empowering"],   "genre": "Pop/R&B"},
        {"title": "Thunder - Imagine Dragons",            "artist": "Imagine Dragons",       "youtube_url": "https://www.youtube.com/watch?v=fKopy74weus", "mood_tags": ["anthemic","rock","powerful"],      "genre": "Alternative Rock"},
    ],
    "romantic": [
        {"title": "Perfect - Ed Sheeran",                 "artist": "Ed Sheeran",            "youtube_url": "https://www.youtube.com/watch?v=2Vv-BfVoq4g", "mood_tags": ["love","ballad","sweet"],           "genre": "Pop"},
        {"title": "Can't Help Falling in Love - Elvis",   "artist": "Elvis Presley",         "youtube_url": "https://www.youtube.com/watch?v=vGJTaP6anOU", "mood_tags": ["classic","romantic","timeless"],   "genre": "Classic Pop"},
        {"title": "All of Me - John Legend",              "artist": "John Legend",           "youtube_url": "https://www.youtube.com/watch?v=450p7goxZqg", "mood_tags": ["soulful","devoted","piano"],       "genre": "R&B/Soul"},
        {"title": "Thinking Out Loud - Ed Sheeran",       "artist": "Ed Sheeran",            "youtube_url": "https://www.youtube.com/watch?v=lp-EO5I60KA", "mood_tags": ["romantic","dance","heartfelt"],    "genre": "Pop Soul"},
        {"title": "La Vie en Rose - Edith Piaf",          "artist": "Edith Piaf",            "youtube_url": "https://www.youtube.com/watch?v=U2NkALee1XA", "mood_tags": ["classic","French","timeless"],     "genre": "Classic"},
    ],
    "nostalgic": [
        {"title": "Don't You (Forget About Me)",          "artist": "Simple Minds",          "youtube_url": "https://www.youtube.com/watch?v=CdqoNKCCt7A", "mood_tags": ["80s","classic","timeless"],        "genre": "New Wave"},
        {"title": "Sweet Home Alabama - Lynyrd Skynyrd",  "artist": "Lynyrd Skynyrd",        "youtube_url": "https://www.youtube.com/watch?v=ye5BuYf8q4o", "mood_tags": ["classic rock","roots","American"], "genre": "Southern Rock"},
        {"title": "Wonderwall - Oasis",                   "artist": "Oasis",                 "youtube_url": "https://www.youtube.com/watch?v=bx1Bh8ZvH84", "mood_tags": ["90s","indie","classic"],           "genre": "Britpop"},
        {"title": "Summer of '69 - Bryan Adams",          "artist": "Bryan Adams",           "youtube_url": "https://www.youtube.com/watch?v=eFjjO_lhf9c", "mood_tags": ["throwback","rock","memories"],     "genre": "Rock"},
        {"title": "Vienna - Billy Joel",                  "artist": "Billy Joel",            "youtube_url": "https://www.youtube.com/watch?v=wccRif2DaGs", "mood_tags": ["reflective","piano","classic"],    "genre": "Classic Pop"},
    ],
}

EMOTION_EMOJIS = {
    "happy": "😊", "sad": "😢", "angry": "😠", "fearful": "😨",
    "relaxed": "😌", "energetic": "⚡", "romantic": "❤️", "nostalgic": "🌅",
}

EMOTION_DESCRIPTIONS = {
    "happy":     "You're radiating positive energy! Here's music to keep the good vibes going.",
    "sad":       "It's okay to feel this way. These songs will sit with you or help lift your spirit.",
    "angry":     "Let it out! These tracks match your intensity and help release the tension.",
    "fearful":   "You're not alone. These songs bring comfort and remind you of your strength.",
    "relaxed":   "Ahh, peaceful vibes. Here's a soundtrack to your calm moment.",
    "energetic": "You're on fire! Fuel that energy with these power-packed tracks.",
    "romantic":  "Love is in the air! Here are some songs to set the perfect mood.",
    "nostalgic": "Walking down memory lane. These classics will take you right back.",
}

def get_recommendations(emotion: str, count: int = 3) -> list:
    return MUSIC_DATABASE.get(emotion, MUSIC_DATABASE["happy"])[:count]

def get_all_emotions() -> list:
    return list(MUSIC_DATABASE.keys())