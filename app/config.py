"""
Application configuration and environment settings
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
LOGS_DIR = BASE_DIR / "logs"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
MODELS_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# Data paths
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
CLASSIFIED_BOOKS_PATH = PROCESSED_DATA_DIR / "classified_books.csv"
CLASSIFIED_ARTICLES_PATH = PROCESSED_DATA_DIR / "classified_articles.csv"
COMBINED_EMOTION_PATH = PROCESSED_DATA_DIR / "combined_emotion.csv"

# Model paths
MODEL_PATH = MODELS_DIR / "random_forest_model.pkl"
VECTORIZER_PATH = MODELS_DIR / "tfidf_vectorizer.pkl"
LABEL_ENCODER_PATH = MODELS_DIR / "label_encoder.pkl"

# Report paths
DAILY_REPORT_PATH = BASE_DIR / "daily_report.json"
DAILY_CHART_PATH = BASE_DIR / "daily_emotion_chart.png"

# API settings
API_V1_STR = "/api/v1"
PROJECT_NAME = "Emotion-Based Recommendation API"
PROJECT_VERSION = "1.0.0"

# FastAPI settings
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "*").split(",")

# Model configuration
TOP_RECOMMENDATIONS = int(os.getenv("TOP_RECOMMENDATIONS", "5"))
