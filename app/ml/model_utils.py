"""
Emotion prediction model utilities
"""
import joblib
from sklearn.base import BaseEstimator
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from pathlib import Path

from app.ml.preprocessing import preprocess_text
from app import config


class ModelManager:
    """Singleton manager for loading and caching ML models"""
    
    _instance = None
    _model = None
    _vectorizer = None
    _label_encoder = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ModelManager, cls).__new__(cls)
            cls._instance._initialize_models()
        return cls._instance
    
    def _initialize_models(self):
        """Load all required models"""
        try:
            self._model = joblib.load(str(config.MODEL_PATH))
            self._vectorizer = joblib.load(str(config.VECTORIZER_PATH))
            self._label_encoder = joblib.load(str(config.LABEL_ENCODER_PATH))
            print("✅ Models loaded successfully")
        except FileNotFoundError as e:
            raise RuntimeError(f"❌ Error loading models: {e}")
    
    @property
    def model(self) -> BaseEstimator:
        return self._model
    
    @property
    def vectorizer(self) -> TfidfVectorizer:
        return self._vectorizer
    
    @property
    def label_encoder(self) -> LabelEncoder:
        return self._label_encoder


def get_model_manager() -> ModelManager:
    """Get the singleton ModelManager instance"""
    return ModelManager()


def predict_emotion(text: str) -> str:
    """
    Predict emotion from input text using the trained model.
    
    Args:
        text: Input text to analyze
        
    Returns:
        Predicted emotion label
        
    Raises:
        RuntimeError: If models are not loaded
    """
    manager = get_model_manager()
    
    # Preprocess text
    processed = preprocess_text(text)
    
    # Vectorize
    vect_text = manager.vectorizer.transform([processed])
    
    # Predict
    prediction = manager.model.predict(vect_text)
    
    # Decode
    emotion = manager.label_encoder.inverse_transform(prediction)[0]
    
    return emotion
