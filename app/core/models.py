"""
Pydantic models for request/response validation
"""
from pydantic import BaseModel, Field
from typing import List, Dict, Optional


class PredictionRequest(BaseModel):
    """Request model for emotion prediction"""
    text: str = Field(..., min_length=1, description="Text to analyze for emotion")


class PredictionResponse(BaseModel):
    """Response model for emotion prediction"""
    emotion: str = Field(..., description="Predicted emotion")


class RecommendationRequest(BaseModel):
    """Request model for content recommendation"""
    text: str = Field(..., min_length=1, description="Text for emotion-based recommendation")
    top_n: int = Field(5, ge=1, le=20, description="Number of recommendations per category")


class ContentItem(BaseModel):
    """Model for a single content item"""
    title: Optional[str] = None
    content: Optional[str] = None
    emotion: Optional[str] = None
    source: Optional[str] = None


class RecommendationResponse(BaseModel):
    """Response model for content recommendation"""
    emotion: str = Field(..., description="Detected emotion")
    books: List[Dict] = Field(default_factory=list, description="Recommended books")
    articles: List[Dict] = Field(default_factory=list, description="Recommended articles")


class DailyReportRequest(BaseModel):
    """Request model for daily emotion report"""
    posts: List[str] = Field(..., min_items=1, description="List of user posts")


class EmotionDistribution(BaseModel):
    """Model for emotion distribution"""
    emotion: str
    percentage: float
    count: int


class DailyReportResponse(BaseModel):
    """Response model for daily emotion report"""
    date: str = Field(..., description="Report date")
    total_posts: int = Field(..., description="Total number of posts analyzed")
    emotion_distribution: Dict[str, float] = Field(..., description="Emotion percentages")
    top_negative_posts: List[Dict] = Field(default_factory=list, description="Notable negative posts")
    recommendations: Dict[str, List[Dict]] = Field(default_factory=dict, description="Content recommendations")
