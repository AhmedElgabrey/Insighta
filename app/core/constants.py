"""
Application constants
"""

# Emotion categories
EMOTIONS = ['sadness', 'anger', 'fear', 'joy', 'surprise', 'love']

# Negative emotions for report filtering
NEGATIVE_EMOTIONS = ['anger', 'sadness', 'fear']

# Mood mapping for recommendations
MOOD_MAP = {
    'sadness': ['joy', 'surprise'],
    'anger': ['love', 'joy'],
    'fear': ['love', 'joy'],
    'joy': ['joy', 'surprise', 'love'],
    'surprise': ['love', 'joy'],
    'love': ['joy', 'love', 'surprise']
}

# Default recommendation count
DEFAULT_TOP_N = 5

# Report chart settings
CHART_FIGSIZE = (8, 5)
CHART_PALETTE = 'Set2'
