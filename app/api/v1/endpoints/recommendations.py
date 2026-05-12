"""
Content recommendation endpoints
"""
from fastapi import APIRouter, HTTPException
from app.core.models import RecommendationRequest, RecommendationResponse
from app.ml.model_utils import predict_emotion
from app.ml.recommender import recommend_content

router = APIRouter(
    prefix="/recommendations",
    tags=["recommendations"],
    responses={404: {"description": "Not found"}},
)


@router.post("/", response_model=RecommendationResponse)
async def get_recommendations(request: RecommendationRequest):
    """
    Get content recommendations based on detected emotion.
    
    Args:
        request: Request containing text and optional top_n
        
    Returns:
        Recommended books and articles based on emotion
    """
    try:
        # Predict emotion
        emotion = predict_emotion(request.text)
        
        # Get recommendations
        recs = recommend_content(emotion, top_n=request.top_n)
        
        return RecommendationResponse(
            emotion=emotion,
            books=recs.get("books", []),
            articles=recs.get("articles", [])
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Recommendation error: {str(e)}")
