"""API request and response schemas."""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from ..scraper.models import Place, BusinessStatus


class SearchRequest(BaseModel):
    """Request schema for search endpoint."""
    query: str = Field(..., description="Search query")
    location: Optional[str] = Field(None, description="Location to search in")
    limit: int = Field(20, ge=1, le=500, description="Maximum number of results")
    filters: Optional[Dict[str, Any]] = Field(None, description="Optional filters")


class PlaceResponse(BaseModel):
    """Response schema for place data."""
    place: Place


class SearchResponse(BaseModel):
    """Response schema for search results."""
    query: str
    location: Optional[str]
    total: int
    places: List[Place]
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class BulkSearchRequest(BaseModel):
    """Request schema for bulk search."""
    queries: List[str] = Field(..., description="List of search queries")
    location: Optional[str] = Field(None, description="Default location for all queries")
    limit_per_query: int = Field(20, ge=1, le=500)
    format: str = Field("json", description="Export format")


class BulkSearchResponse(BaseModel):
    """Response schema for bulk search."""
    job_id: str
    status: str
    total_queries: int
    created_at: datetime = Field(default_factory=datetime.utcnow)


class JobStatus(BaseModel):
    """Job status response."""
    job_id: str
    status: str  # pending, processing, completed, failed
    progress: int  # 0-100
    total_queries: int
    completed_queries: int
    total_places: int
    created_at: datetime
    updated_at: datetime
    error: Optional[str] = None


class ErrorResponse(BaseModel):
    """Error response schema."""
    error: str
    detail: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    version: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
