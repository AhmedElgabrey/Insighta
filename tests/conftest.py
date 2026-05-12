"""Test configuration and fixtures"""
import pytest
from pathlib import Path


@pytest.fixture
def sample_texts():
    """Sample texts for testing"""
    return {
        "positive": "I am so happy and excited about this amazing day!",
        "negative": "This is terrible and makes me very angry.",
        "neutral": "The weather is cloudy.",
        "mixed": "I love this but I'm also scared"
    }


@pytest.fixture
def sample_posts():
    """Sample posts for daily report testing"""
    return [
        "I feel great today, everything is wonderful!",
        "I'm so angry about this situation.",
        "This is amazing, I love it so much!",
        "I'm feeling sad and lonely.",
        "This surprises me in a good way!"
    ]
