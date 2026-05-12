"""
Content recommendation engine
"""
import pandas as pd
from typing import Dict, List
from pathlib import Path

from app import config
from app.core.constants import MOOD_MAP


# Cache dataframes to avoid repeated disk reads
_books_df_cache = None
_articles_df_cache = None


def _load_books_data() -> pd.DataFrame:
    """Load classified books data with caching"""
    global _books_df_cache
    if _books_df_cache is None:
        _books_df_cache = pd.read_csv(str(config.CLASSIFIED_BOOKS_PATH))
    return _books_df_cache


def _load_articles_data() -> pd.DataFrame:
    """Load classified articles data with caching"""
    global _articles_df_cache
    if _articles_df_cache is None:
        _articles_df_cache = pd.read_csv(str(config.CLASSIFIED_ARTICLES_PATH))
    return _articles_df_cache


def recommend_content(emotion: str, top_n: int = None) -> Dict[str, List[Dict]]:
    """
    Recommend books and articles based on detected emotion.
    
    Args:
        emotion: Detected emotion label
        top_n: Number of recommendations per category (default from config)
        
    Returns:
        Dictionary with 'books' and 'articles' lists
    """
    if top_n is None:
        top_n = config.TOP_RECOMMENDATIONS
    
    books_df = _load_books_data()
    articles_df = _load_articles_data()
    
    # Get direct recommendations for detected emotion
    book_recs = books_df[books_df['emotion'] == emotion].head(top_n)
    article_recs = articles_df[articles_df['emotion'] == emotion].head(top_n)
    
    return {
        "books": book_recs.to_dict(orient='records'),
        "articles": article_recs.to_dict(orient='records')
    }


def recommend_mood_based_content(emotion: str, top_n: int = None) -> Dict[str, List[Dict]]:
    """
    Recommend content based on mood mapping (emotion -> target emotions).
    
    Args:
        emotion: Current detected emotion
        top_n: Number of recommendations per category
        
    Returns:
        Dictionary with 'books' and 'articles' lists for target emotions
    """
    if top_n is None:
        top_n = config.TOP_RECOMMENDATIONS
    
    target_emotions = MOOD_MAP.get(emotion, [emotion])
    books_df = _load_books_data()
    articles_df = _load_articles_data()
    
    book_recs = books_df[books_df['emotion'].isin(target_emotions)].head(top_n)
    article_recs = articles_df[articles_df['emotion'].isin(target_emotions)].head(top_n)
    
    return {
        "books": book_recs.to_dict(orient='records'),
        "articles": article_recs.to_dict(orient='records')
    }
