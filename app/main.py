"""
FastAPI application entry point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app import config
from app.api.v1.endpoints import emotions, recommendations, reports

# Create FastAPI instance
app = FastAPI(
    title=config.PROJECT_NAME,
    description="Predict emotion, recommend content, and generate daily reports.",
    version=config.PROJECT_VERSION,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=config.ALLOWED_HOSTS if config.ALLOWED_HOSTS != ["*"] else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint
@app.get("/", tags=["health"])
async def root():
    """Health check endpoint"""
    return {"message": "✅ API is running!", "version": config.PROJECT_VERSION}


@app.get("/health", tags=["health"])
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "version": config.PROJECT_VERSION,
        "project": config.PROJECT_NAME
    }


# Include routers
app.include_router(
    emotions.router,
    prefix=config.API_V1_STR
)

app.include_router(
    recommendations.router,
    prefix=config.API_V1_STR
)

app.include_router(
    reports.router,
    prefix=config.API_V1_STR
)


# Exception handlers
@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Global exception handler"""
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "error": str(exc)}
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=config.DEBUG
    )
