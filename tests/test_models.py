"""Tests for data models."""

import pytest
from datetime import datetime
from src.scraper.models import Place, Coordinates, WorkingHours, ReviewsBreakdown


def test_coordinates_validation():
    """Test coordinate validation."""
    # Valid coordinates
    coords = Coordinates(latitude=40.7128, longitude=-74.0060)
    assert coords.latitude == 40.7128
    assert coords.longitude == -74.0060

    # Invalid latitude
    with pytest.raises(ValueError):
        Coordinates(latitude=100.0, longitude=0.0)

    # Invalid longitude
    with pytest.raises(ValueError):
        Coordinates(latitude=0.0, longitude=200.0)


def test_reviews_breakdown():
    """Test reviews breakdown."""
    breakdown = ReviewsBreakdown(
        score_1=10,
        score_2=20,
        score_3=30,
        score_4=40,
        score_5=50
    )

    assert breakdown.total == 150
    assert breakdown.score_5 == 50


def test_place_model():
    """Test Place model."""
    place = Place(
        name="Test Restaurant",
        place_id="test_123",
        address="123 Main St, New York, NY",
        coordinates=Coordinates(latitude=40.7128, longitude=-74.0060),
        category="Restaurant",
        maps_url="https://maps.google.com/test"
    )

    assert place.name == "Test Restaurant"
    assert place.place_id == "test_123"
    assert place.coordinates.latitude == 40.7128
    assert isinstance(place.scraped_at, datetime)


def test_place_to_flat_dict():
    """Test Place to flat dictionary conversion."""
    place = Place(
        name="Test Place",
        place_id="test_123",
        address="123 Main St",
        coordinates=Coordinates(latitude=40.7128, longitude=-74.0060),
        category="Test",
        maps_url="https://maps.google.com/test",
        rating=4.5,
        reviews_count=100
    )

    flat = place.to_flat_dict()

    assert flat['name'] == "Test Place"
    assert flat['latitude'] == 40.7128
    assert flat['longitude'] == -74.0060
    assert flat['rating'] == 4.5
    assert 'coordinates' not in flat  # Should be flattened
