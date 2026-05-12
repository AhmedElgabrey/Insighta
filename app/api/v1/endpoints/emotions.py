"""
Emotion prediction endpoints
"""
from fastapi import APIRouter, HTTPException, Query
from app.core.models import PredictionRequest, PredictionResponse
from app.ml.model_utils import predict_emotion

router = APIRouter(
    prefix="/emotions",
    tags=["emotions"],
    responses={404: {"description": "Not found"}},
)


@router.get("/predict", response_model=PredictionResponse)
async def predict_emotion_get(
    text: str = Query(..., min_length=1, description="Text to analyze")
):
    """
    Predict emotion from text (GET method).
    
    Args:
        text: Input text to analyze
        
    Returns:
        Predicted emotion
    """
    try:
        emotion = predict_emotion(text)
        return PredictionResponse(emotion=emotion)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")


@router.post("/predict", response_model=PredictionResponse)
async def predict_emotion_post(request: PredictionRequest):
    """
    Predict emotion from text (POST method).
    
    Args:
        request: Request containing text to analyze
        
    Returns:
        Predicted emotion
    """
    try:
        emotion = predict_emotion(request.text)
        return PredictionResponse(emotion=emotion)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")
