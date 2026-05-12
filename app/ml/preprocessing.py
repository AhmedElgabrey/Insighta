"""
Text preprocessing utilities for emotion analysis
"""
import re
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download NLTK data (comment out after first run)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('wordnet')
    nltk.download('averaged_perceptron_tagger')
    nltk.download('omw-1.4')

lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words("english"))


def preprocess_text(text: str) -> str:
    """
    Clean the input text by applying:
    - Lowercasing
    - Removing special characters
    - Tokenization
    - Lemmatization
    - Stopword removal
    
    Args:
        text: Raw input text
        
    Returns:
        Cleaned and lemmatized text
    """
    # Lowercase
    text = text.lower()
    
    # Remove special characters (keep only letters and spaces)
    text = re.sub(r"[^a-z\s]", "", text)
    
    # Tokenize
    tokens = word_tokenize(text)
    
    # Lemmatize and remove stopwords
    lemmatized = [
        lemmatizer.lemmatize(word)
        for word in tokens if word not in stop_words and len(word) > 0
    ]
    
    return " ".join(lemmatized)
