"""
Daily report endpoints
"""
from fastapi import APIRouter, HTTPException
from typing import Dict, Any

from app.core.models import DailyReportRequest, DailyReportResponse
from app.reports.daily_emotion_report import generate_daily_emotion_report

router = APIRouter(
    prefix="/reports",
    tags=["reports"],
    responses={404: {"description": "Not found"}},
)


@router.post("/daily-emotion", response_model=DailyReportResponse)
async def generate_daily_report(request: DailyReportRequest) -> DailyReportResponse:
    """
    Generate a daily emotion report from user posts.
    
    Args:
        request: Request containing list of posts
        
    Returns:
        Daily report with emotion distribution and recommendations
    """
    try:
        report = generate_daily_emotion_report(request.posts)
        
        return DailyReportResponse(
            date=report["date"],
            total_posts=report["total_posts"],
            emotion_distribution=report["emotion_distribution"],
            top_negative_posts=report["top_negative_posts"],
            recommendations=report.get("recommendations", {})
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Report generation error: {str(e)}")
