"""Data models for Google Maps scraper using Pydantic."""

from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class BusinessStatus(str, Enum):
    """Business operational status."""
    OPERATIONAL = "OPERATIONAL"
    TEMPORARILY_CLOSED = "TEMPORARILY_CLOSED"
    PERMANENTLY_CLOSED = "PERMANENTLY_CLOSED"
    UNKNOWN = "UNKNOWN"


class Coordinates(BaseModel):
    """Geographic coordinates."""
    latitude: float = Field(..., ge=-90, le=90, description="Latitude coordinate")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude coordinate")


class WorkingHours(BaseModel):
    """Weekly working hours schedule."""
    monday: Optional[str] = None
    tuesday: Optional[str] = None
    wednesday: Optional[str] = None
    thursday: Optional[str] = None
    friday: Optional[str] = None
    saturday: Optional[str] = None
    sunday: Optional[str] = None

    def to_dict(self) -> Dict[str, Optional[str]]:
        """Convert to dictionary format."""
        return self.model_dump()


class ReviewsBreakdown(BaseModel):
    """Breakdown of reviews by star rating."""
    score_1: int = Field(default=0, ge=0, description="Number of 1-star reviews")
    score_2: int = Field(default=0, ge=0, description="Number of 2-star reviews")
    score_3: int = Field(default=0, ge=0, description="Number of 3-star reviews")
    score_4: int = Field(default=0, ge=0, description="Number of 4-star reviews")
    score_5: int = Field(default=0, ge=0, description="Number of 5-star reviews")

    @property
    def total(self) -> int:
        """Total number of reviews."""
        return self.score_1 + self.score_2 + self.score_3 + self.score_4 + self.score_5


class Owner(BaseModel):
    """Business owner information."""
    profile_id: Optional[str] = None
    name: Optional[str] = None
    link: Optional[str] = None


class PopularTimes(BaseModel):
    """Popular times data for a business."""
    day: str
    hours: List[int] = Field(default_factory=list, description="Popularity by hour (0-100)")


class Place(BaseModel):
    """Complete business/place information from Google Maps."""

    # Basic Information
    name: str = Field(..., description="Business name")
    place_id: str = Field(..., description="Google Place ID")
    google_id: Optional[str] = Field(None, description="Google Feature ID")
    cid: Optional[str] = Field(None, description="Customer ID")
    kgmid: Optional[str] = Field(None, description="Knowledge Graph Machine ID")

    # Location
    address: str = Field(..., description="Full formatted address")
    street: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    postal_code: Optional[str] = None
    country: Optional[str] = None
    country_code: Optional[str] = None
    coordinates: Coordinates
    timezone: Optional[str] = None
    plus_code: Optional[str] = Field(None, description="Open Location Code")
    located_in: Optional[str] = Field(None, description="Parent location")

    # Contact
    phone: Optional[str] = None
    website: Optional[str] = None

    # Business Information
    category: str = Field(..., description="Primary business category")
    subtypes: List[str] = Field(default_factory=list, description="All business categories")
    description: Optional[str] = None

    # Ratings & Reviews
    rating: Optional[float] = Field(None, ge=0, le=5, description="Average rating (0-5)")
    reviews_count: int = Field(default=0, ge=0, description="Total number of reviews")
    reviews_breakdown: Optional[ReviewsBreakdown] = None
    reviews_url: Optional[str] = None

    # Pricing & Service
    price_range: Optional[str] = Field(None, description="Price level (e.g., $$, $$$)")
    service_area: Optional[str] = None

    # Status & Verification
    business_status: BusinessStatus = BusinessStatus.OPERATIONAL
    verified: bool = Field(default=False, description="Whether business is verified/claimed")

    # Hours
    working_hours: Optional[WorkingHours] = None
    popular_times: List[PopularTimes] = Field(default_factory=list)
    typical_time_spent: Optional[str] = None

    # Media
    photo_url: Optional[str] = Field(None, description="Main photo URL")
    photos_count: int = Field(default=0, ge=0)
    logo_url: Optional[str] = None
    street_view_url: Optional[str] = None

    # Links & Actions
    maps_url: str = Field(..., description="Google Maps URL")
    menu_link: Optional[str] = None
    reservation_links: List[str] = Field(default_factory=list)
    order_links: List[str] = Field(default_factory=list)
    booking_link: Optional[str] = None

    # Owner
    owner: Optional[Owner] = None

    # Attributes
    attributes: Dict[str, Any] = Field(
        default_factory=dict,
        description="Additional attributes (wheelchair accessible, LGBTQ+ friendly, etc.)"
    )

    # Metadata
    scraped_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        """Pydantic configuration."""
        use_enum_values = True
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }

    def to_flat_dict(self) -> Dict[str, Any]:
        """
        Convert to a flat dictionary suitable for CSV export.
        Nested objects are serialized to strings.
        """
        data = self.model_dump()
        flat = {}

        # Basic fields
        simple_fields = [
            'name', 'place_id', 'google_id', 'cid', 'kgmid',
            'address', 'street', 'city', 'state', 'postal_code', 'country', 'country_code',
            'timezone', 'plus_code', 'located_in',
            'phone', 'website',
            'category', 'description',
            'rating', 'reviews_count', 'reviews_url',
            'price_range', 'service_area',
            'business_status', 'verified',
            'typical_time_spent',
            'photo_url', 'photos_count', 'logo_url', 'street_view_url',
            'maps_url', 'menu_link', 'booking_link',
            'scraped_at'
        ]

        for field in simple_fields:
            flat[field] = data.get(field)

        # Coordinates
        if data.get('coordinates'):
            flat['latitude'] = data['coordinates']['latitude']
            flat['longitude'] = data['coordinates']['longitude']

        # Subtypes as comma-separated
        flat['subtypes'] = ', '.join(data.get('subtypes', []))

        # Reviews breakdown
        if data.get('reviews_breakdown'):
            rb = data['reviews_breakdown']
            flat['reviews_1_star'] = rb.get('score_1', 0)
            flat['reviews_2_star'] = rb.get('score_2', 0)
            flat['reviews_3_star'] = rb.get('score_3', 0)
            flat['reviews_4_star'] = rb.get('score_4', 0)
            flat['reviews_5_star'] = rb.get('score_5', 0)

        # Working hours as JSON string
        if data.get('working_hours'):
            import json
            flat['working_hours'] = json.dumps(data['working_hours'])

        # Links as comma-separated
        flat['reservation_links'] = ', '.join(data.get('reservation_links', []))
        flat['order_links'] = ', '.join(data.get('order_links', []))

        # Owner
        if data.get('owner'):
            flat['owner_name'] = data['owner'].get('name')
            flat['owner_profile_id'] = data['owner'].get('profile_id')
            flat['owner_link'] = data['owner'].get('link')

        # Attributes as JSON string
        if data.get('attributes'):
            import json
            flat['attributes'] = json.dumps(data['attributes'])

        return flat


class SearchFilters(BaseModel):
    """Filters for search queries."""
    min_rating: Optional[float] = Field(None, ge=0, le=5)
    max_rating: Optional[float] = Field(None, ge=0, le=5)
    has_website: Optional[bool] = None
    has_phone: Optional[bool] = None
    min_reviews: Optional[int] = Field(None, ge=0)
    is_open_now: Optional[bool] = None
    price_range: Optional[List[str]] = None
    business_status: Optional[List[BusinessStatus]] = None
