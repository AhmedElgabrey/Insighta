import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
from datetime import date
import json
from typing import List, Dict
from src.backend.model_utils import predict_emotion
from src.backend.recommender import recommend_content



def generate_daily_emotion_report(posts: List[str], model, vectorizer, label_encoder) -> Dict:
    """
    Create a daily report on the emotions extracted from user posts.
    """
    emotions = [predict_emotion(p) for p in posts]
    emotion_counts = dict(Counter(emotions))
    total = sum(emotion_counts.values())
    emotion_distribution = {
        emo: round((count / total) * 100, 2) for emo, count in emotion_counts.items()
    }

    # Graphs
    plt.figure(figsize=(8, 5))
    sns.barplot(x=list(emotion_distribution.keys()), y=list(emotion_distribution.values()), palette='Set2')
    plt.title("Daily Emotion Distribution")
    plt.xlabel("Feelings")
    plt.ylabel("Percentage (%)")
    plt.tight_layout()
    plt.savefig("daily_emotion_chart.png")
    plt.close()

    # Negative posts
    negative_emotions = ['anger', 'sadness', 'fear']
    top_negative = [
        {"text": text, "emotion": emo}
        for text, emo in zip(posts, emotions) if emo in negative_emotions
    ][:3]

    dominant_negative = top_negative[0]['emotion'] if top_negative else 'joy'
    recommendations = recommend_content(dominant_negative)

    report = {
        "date": str(date.today()),
        "total_posts": total,
        "emotion_distribution": emotion_distribution,
        "top_negative_posts": top_negative,
    }

    with open("daily_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=4)

    return report