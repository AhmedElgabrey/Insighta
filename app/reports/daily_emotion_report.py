"""
Daily emotion report generation
"""
import json
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
from datetime import date
from typing import List, Dict

from app.ml.model_utils import predict_emotion
from app.ml.recommender import recommend_mood_based_content
from app.core.constants import NEGATIVE_EMOTIONS
from app import config


def generate_daily_emotion_report(posts: List[str]) -> Dict:
    """
    Create a comprehensive daily report on emotions extracted from user posts.
    
    Args:
        posts: List of user posts to analyze
        
    Returns:
        Dictionary containing emotion analysis and recommendations
    """
    # Predict emotions for all posts
    emotions = [predict_emotion(post) for post in posts]
    
    # Calculate emotion distribution
    emotion_counts = dict(Counter(emotions))
    total = sum(emotion_counts.values())
    emotion_distribution = {
        emotion: round((count / total) * 100, 2)
        for emotion, count in emotion_counts.items()
    }
    
    # Generate visualization
    _generate_emotion_chart(emotion_distribution)
    
    # Extract negative posts for attention
    negative_posts = [
        {"text": text, "emotion": emotion}
        for text, emotion in zip(posts, emotions)
        if emotion in NEGATIVE_EMOTIONS
    ]
    top_negative = negative_posts[:3]
    
    # Generate recommendations based on dominant negative emotion
    recommendations = {}
    if top_negative:
        dominant_emotion = top_negative[0]['emotion']
        recommendations = recommend_mood_based_content(dominant_emotion)
    
    # Compile report
    report = {
        "date": str(date.today()),
        "total_posts": total,
        "emotion_distribution": emotion_distribution,
        "top_negative_posts": top_negative,
        "recommendations": recommendations,
    }
    
    # Save report to file
    _save_report_json(report)
    
    return report


def _generate_emotion_chart(emotion_distribution: Dict[str, float]) -> None:
    """
    Generate and save a bar chart for emotion distribution.
    
    Args:
        emotion_distribution: Dictionary of emotions and their percentages
    """
    try:
        plt.figure(figsize=config.CHART_FIGSIZE)
        sns.barplot(
            x=list(emotion_distribution.keys()),
            y=list(emotion_distribution.values()),
            palette=config.CHART_PALETTE
        )
        plt.title("Daily Emotion Distribution")
        plt.xlabel("Emotions")
        plt.ylabel("Percentage (%)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(str(config.DAILY_CHART_PATH), dpi=100, bbox_inches='tight')
        plt.close()
        print(f"✅ Chart saved to {config.DAILY_CHART_PATH}")
    except Exception as e:
        print(f"⚠️ Error saving chart: {e}")


def _save_report_json(report: Dict) -> None:
    """
    Save report to JSON file.
    
    Args:
        report: Report dictionary to save
    """
    try:
        with open(str(config.DAILY_REPORT_PATH), "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=4)
        print(f"✅ Report saved to {config.DAILY_REPORT_PATH}")
    except Exception as e:
        print(f"❌ Error saving report: {e}")
