"""Tests for export functionality."""

import pytest
from pathlib import Path
import json
from src.scraper.models import Place, Coordinates
from src.exporters import CSVExporter, JSONExporter


@pytest.fixture
def sample_places():
    """Create sample places for testing."""
    return [
        Place(
            name="Restaurant A",
            place_id="place_1",
            address="123 Main St",
            coordinates=Coordinates(latitude=40.7128, longitude=-74.0060),
            category="Restaurant",
            maps_url="https://maps.google.com/1",
            rating=4.5,
            reviews_count=100
        ),
        Place(
            name="Restaurant B",
            place_id="place_2",
            address="456 Oak Ave",
            coordinates=Coordinates(latitude=40.7589, longitude=-73.9851),
            category="Restaurant",
            maps_url="https://maps.google.com/2",
            rating=4.2,
            reviews_count=75
        )
    ]


def test_csv_export_to_string(sample_places):
    """Test CSV export to string."""
    csv_content = CSVExporter.export_to_string(sample_places)

    assert "Restaurant A" in csv_content
    assert "Restaurant B" in csv_content
    assert "place_1" in csv_content
    assert "4.5" in csv_content


def test_json_export_to_string(sample_places):
    """Test JSON export to string."""
    json_content = JSONExporter.export_to_string(sample_places)
    data = json.loads(json_content)

    assert "places" in data
    assert "metadata" in data
    assert len(data["places"]) == 2
    assert data["metadata"]["total"] == 2


def test_empty_export():
    """Test exporting empty list."""
    csv_content = CSVExporter.export_to_string([])
    assert csv_content == ""

    json_content = JSONExporter.export_to_string([])
    assert json_content == "{}"
