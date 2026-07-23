"""
Emotion Detector — keyword + TextBlob sentiment analysis
"""
import re
from textblob import TextBlob

EMOTION_KEYWORDS = {
    "happy":     ["happy","joy","excited","great","wonderful","awesome","amazing","fantastic",
                  "cheerful","elated","delighted","glad","thrilled","ecstatic","blessed",
                  "love","celebrate","fun","laugh"],
    "sad":       ["sad","crying","depressed","heartbroken","unhappy","miserable","lonely",
                  "grief","sorrow","tears","hurt","pain","broken","lost","hopeless",
                  "gloomy","down","blue","upset","devastated"],
    "angry":     ["angry","furious","rage","mad","frustrated","annoyed","irritated","hate",
                  "disgusted","outraged","livid","fuming","enraged","resentful","bitter"],
    "fearful":   ["scared","afraid","fear","anxious","worried","nervous","terrified","panic",
                  "dread","horror","frightened","uneasy","apprehensive","stress","tense","overwhelmed"],
    "relaxed":   ["calm","relaxed","peaceful","chill","serene","tranquil","comfortable",
                  "content","mellow","quiet","soothing","meditate","zen","breathe","rest"],
    "energetic": ["pumped","hyped","energy","workout","run","gym","power","motivated","strong",
                  "fired up","intense","beast mode","grind","hustle","push","move","active"],
    "romantic":  ["love","romance","crush","miss","darling","baby","heart","kiss","date",
                  "relationship","couple","together","forever","feelings","affection","adore","passionate"],
    "nostalgic": ["memories","childhood","old times","past","nostalgia","throwback","used to",
                  "long ago","back then","reminisce","years ago","vintage","classic","simpler times"],
}

def detect_emotion(text: str) -> dict:
    text_lower = text.lower()
    blob = TextBlob(text)
    pol  = blob.sentiment.polarity
    subj = blob.sentiment.subjectivity

    scores = {e: 0.0 for e in EMOTION_KEYWORDS}

    for emotion, keywords in EMOTION_KEYWORDS.items():
        for kw in keywords:
            if kw in text_lower:
                scores[emotion] += 1.0
                if re.search(r'\b' + re.escape(kw) + r'\b', text_lower):
                    scores[emotion] += 0.5

    if pol > 0.3:
        scores["happy"]    += pol * 2
        scores["energetic"] += pol
    elif pol < -0.3:
        scores["sad"]   += abs(pol) * 2
        scores["angry"] += abs(pol)

    primary = max(scores, key=scores.get)
    if scores[primary] == 0:
        primary = "happy" if pol > 0.1 else ("sad" if pol < -0.1 else "relaxed")

    total = sum(scores.values()) or 1
    conf  = min(round(scores[primary] / total * 100, 1), 95.0)
    top   = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    top3  = [(e, round(s / total * 100, 1)) for e, s in top[:3] if s > 0]

    return {
        "primary_emotion":        primary,
        "confidence":             conf,
        "sentiment_polarity":     round(pol, 3),
        "sentiment_subjectivity": round(subj, 3),
        "top_emotions":           top3,
        "all_scores":             scores,
    }


if __name__ == "__main__":
    tests = [
        "I feel so happy today! Everything is amazing!",
        "I'm really sad and lonely. Miss my old friends.",
        "So angry and frustrated with everything!",
        "Super pumped for the gym workout today!",
        "Missing the good old days with childhood friends",
    ]
    for t in tests:
        r = detect_emotion(t)
        print(f"Text   : {t}")
        print(f"Emotion: {r['primary_emotion'].upper()}  ({r['confidence']}% confidence)\n")