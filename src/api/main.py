"""FastAPI application main module."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

from .routes import router
from config import settings

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Google Maps Scraper API",
    description="API for scraping business data from Google Maps",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(router)


@app.on_event("startup")
async def startup_event():
    """Startup event handler."""
    logger.info("Starting Google Maps Scraper API")
    logger.info(f"API host: {settings.API_HOST}:{settings.API_PORT}")


@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown event handler."""
    logger.info("Shutting down Google Maps Scraper API")


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "name": "Google Maps Scraper API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/api/v1/health"
    }


if __name__ == "__main__":
    import uvicorn
    import os

    # Use PORT from environment (for Render, Railway, etc.) or fall back to settings
    port = int(os.environ.get("PORT", settings.API_PORT))

    uvicorn.run(
        app,
        host=settings.API_HOST,
        port=port,
        workers=settings.API_WORKERS
    )
