"""Geographic utilities for location handling."""

import math
from typing import Tuple, List, Optional
import logging

logger = logging.getLogger(__name__)


def geocode_location(location: str) -> Optional[Tuple[float, float]]:
    """
    Geocode a location string to coordinates.

    Note: This is a placeholder. In production, use a geocoding API like:
    - Google Geocoding API
    - Nominatim (OpenStreetMap)
    - Mapbox Geocoding

    Args:
        location: Location string (e.g., "New York, NY")

    Returns:
        Tuple of (latitude, longitude) or None if geocoding fails
    """
    # This is a simplified version. You would implement actual API calls here.
    logger.warning("geocode_location is a placeholder. Implement with a real geocoding API.")
    return None


def calculate_distance(
    lat1: float,
    lon1: float,
    lat2: float,
    lon2: float,
    unit: str = "km"
) -> float:
    """
    Calculate distance between two points using Haversine formula.

    Args:
        lat1: Latitude of first point
        lon1: Longitude of first point
        lat2: Latitude of second point
        lon2: Longitude of second point
        unit: Unit for distance ('km' or 'miles')

    Returns:
        Distance in specified unit
    """
    # Earth radius in kilometers
    R = 6371.0

    # Convert to radians
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)

    # Differences
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad

    # Haversine formula
    a = math.sin(dlat / 2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    distance = R * c

    if unit.lower() == "miles":
        distance *= 0.621371  # Convert km to miles

    return distance


def create_grid(
    min_lat: float,
    min_lon: float,
    max_lat: float,
    max_lon: float,
    grid_size_km: float = 5.0
) -> List[Tuple[Tuple[float, float], Tuple[float, float]]]:
    """
    Create a grid of bounding boxes for comprehensive area coverage.

    Args:
        min_lat: Minimum latitude
        min_lon: Minimum longitude
        max_lat: Maximum latitude
        max_lon: Maximum longitude
        grid_size_km: Size of each grid cell in kilometers

    Returns:
        List of bounding boxes, each as ((min_lat, min_lon), (max_lat, max_lon))
    """
    # Approximate degrees per kilometer (varies by latitude)
    avg_lat = (min_lat + max_lat) / 2
    lat_deg_per_km = 1 / 110.574  # Approximately constant
    lon_deg_per_km = 1 / (111.320 * math.cos(math.radians(avg_lat)))

    # Calculate grid dimensions
    lat_step = grid_size_km * lat_deg_per_km
    lon_step = grid_size_km * lon_deg_per_km

    grid = []
    current_lat = min_lat

    while current_lat < max_lat:
        current_lon = min_lon
        while current_lon < max_lon:
            box_min_lat = current_lat
            box_min_lon = current_lon
            box_max_lat = min(current_lat + lat_step, max_lat)
            box_max_lon = min(current_lon + lon_step, max_lon)

            grid.append(((box_min_lat, box_min_lon), (box_max_lat, box_max_lon)))

            current_lon += lon_step
        current_lat += lat_step

    logger.info(f"Created grid with {len(grid)} cells")
    return grid


def parse_coordinates(coord_str: str) -> Optional[Tuple[float, float]]:
    """
    Parse coordinate string in various formats.

    Supports:
    - "lat,lon" (e.g., "40.7128,-74.0060")
    - "lat, lon"
    - "(lat, lon)"

    Args:
        coord_str: Coordinate string

    Returns:
        Tuple of (latitude, longitude) or None if parsing fails
    """
    try:
        # Remove parentheses and whitespace
        coord_str = coord_str.strip("() ")
        parts = [p.strip() for p in coord_str.split(",")]

        if len(parts) != 2:
            return None

        lat = float(parts[0])
        lon = float(parts[1])

        # Validate ranges
        if -90 <= lat <= 90 and -180 <= lon <= 180:
            return (lat, lon)
        return None
    except (ValueError, AttributeError):
        return None
