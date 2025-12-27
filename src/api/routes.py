"""API route handlers."""

from fastapi import APIRouter, HTTPException, BackgroundTasks
from typing import Dict, Any
import logging
import uuid
from datetime import datetime

from .schemas import (
    SearchRequest, SearchResponse, PlaceResponse,
    BulkSearchRequest, BulkSearchResponse, JobStatus,
    ErrorResponse, HealthResponse
)
from ..scraper import GoogleMapsScraper, SearchFilters
from ..scraper.search import SearchQuery
from ..exporters import CSVExporter, ExcelExporter, JSONExporter
from config import settings

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1", tags=["scraper"])

# In-memory job storage (use Redis or database in production)
jobs: Dict[str, Dict[str, Any]] = {}


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint."""
    return HealthResponse(status="healthy", version="1.0.0")


@router.post("/search", response_model=SearchResponse)
async def search_places(request: SearchRequest):
    """
    Search for places on Google Maps.

    Returns a list of places matching the search criteria.
    """
    try:
        # Build search query
        query = SearchQuery(
            query=request.query,
            location=request.location
        )

        # Build filters
        filters = None
        if request.filters:
            filters = SearchFilters(**request.filters)

        # Perform search
        async with GoogleMapsScraper() as scraper:
            places = await scraper.search(query, limit=request.limit, filters=filters)

        return SearchResponse(
            query=request.query,
            location=request.location,
            total=len(places),
            places=places
        )

    except Exception as e:
        logger.error(f"Search failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/place/{place_id}", response_model=PlaceResponse)
async def get_place(place_id: str):
    """
    Get detailed information for a specific place by ID.
    """
    try:
        async with GoogleMapsScraper() as scraper:
            place = await scraper.get_place_by_id(place_id)

        if not place:
            raise HTTPException(status_code=404, detail=f"Place not found: {place_id}")

        return PlaceResponse(place=place)

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to fetch place: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/bulk", response_model=BulkSearchResponse)
async def bulk_search(request: BulkSearchRequest, background_tasks: BackgroundTasks):
    """
    Perform bulk search for multiple queries.

    This endpoint starts a background job and returns a job ID.
    Use the /status/{job_id} endpoint to check progress.
    """
    try:
        # Create job
        job_id = str(uuid.uuid4())
        jobs[job_id] = {
            "status": "pending",
            "progress": 0,
            "total_queries": len(request.queries),
            "completed_queries": 0,
            "total_places": 0,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
            "format": request.format,
            "places": []
        }

        # Start background task
        background_tasks.add_task(
            process_bulk_search,
            job_id,
            request.queries,
            request.location,
            request.limit_per_query
        )

        return BulkSearchResponse(
            job_id=job_id,
            status="pending",
            total_queries=len(request.queries)
        )

    except Exception as e:
        logger.error(f"Failed to start bulk search: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/status/{job_id}", response_model=JobStatus)
async def get_job_status(job_id: str):
    """
    Get the status of a bulk search job.
    """
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail=f"Job not found: {job_id}")

    job = jobs[job_id]

    return JobStatus(
        job_id=job_id,
        status=job["status"],
        progress=job["progress"],
        total_queries=job["total_queries"],
        completed_queries=job["completed_queries"],
        total_places=job["total_places"],
        created_at=job["created_at"],
        updated_at=job["updated_at"],
        error=job.get("error")
    )


@router.get("/export/{job_id}")
async def export_results(job_id: str, format: str = "json"):
    """
    Export the results of a completed job.
    """
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail=f"Job not found: {job_id}")

    job = jobs[job_id]

    if job["status"] != "completed":
        raise HTTPException(
            status_code=400,
            detail=f"Job is not completed. Current status: {job['status']}"
        )

    places = job["places"]

    try:
        if format == "csv":
            from fastapi.responses import StreamingResponse
            import io

            csv_content = CSVExporter.export_to_string(places)
            return StreamingResponse(
                io.StringIO(csv_content),
                media_type="text/csv",
                headers={"Content-Disposition": f"attachment; filename=results_{job_id}.csv"}
            )

        elif format == "json":
            from fastapi.responses import JSONResponse
            data = {
                "places": [p.model_dump(mode='json') for p in places],
                "metadata": {
                    "total": len(places),
                    "job_id": job_id,
                    "exported_at": datetime.utcnow().isoformat()
                }
            }
            return JSONResponse(content=data)

        else:
            raise HTTPException(status_code=400, detail=f"Unsupported format: {format}")

    except Exception as e:
        logger.error(f"Export failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


async def process_bulk_search(
    job_id: str,
    queries: list[str],
    default_location: str | None,
    limit_per_query: int
):
    """Background task to process bulk search."""
    try:
        jobs[job_id]["status"] = "processing"
        jobs[job_id]["updated_at"] = datetime.utcnow()

        # Build search queries
        search_queries = [
            SearchQuery(query=q, location=default_location)
            for q in queries
        ]

        # Perform bulk search
        async with GoogleMapsScraper() as scraper:
            results = await scraper.bulk_search(search_queries, limit_per_query=limit_per_query)

        # Combine all places
        all_places = []
        for places in results.values():
            all_places.extend(places)

        # Update job
        jobs[job_id]["status"] = "completed"
        jobs[job_id]["progress"] = 100
        jobs[job_id]["completed_queries"] = len(queries)
        jobs[job_id]["total_places"] = len(all_places)
        jobs[job_id]["places"] = all_places
        jobs[job_id]["updated_at"] = datetime.utcnow()

    except Exception as e:
        logger.error(f"Bulk search job {job_id} failed: {e}")
        jobs[job_id]["status"] = "failed"
        jobs[job_id]["error"] = str(e)
        jobs[job_id]["updated_at"] = datetime.utcnow()
