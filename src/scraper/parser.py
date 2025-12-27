"""Parser for extracting data from Google Maps HTML and JSON responses."""

import re
import json
import logging
from typing import Optional, Dict, Any, List
from datetime import datetime
from selectolax.parser import HTMLParser

from .models import (
    Place, Coordinates, WorkingHours, ReviewsBreakdown,
    BusinessStatus, Owner
)

logger = logging.getLogger(__name__)


class GoogleMapsParser:
    """Parser for Google Maps data extraction."""

    @staticmethod
    def extract_place_data(html: str, place_id: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """
        Extract place data from Google Maps HTML.

        Args:
            html: HTML content from Google Maps
            place_id: Optional place ID if known

        Returns:
            Dictionary of extracted place data or None
        """
        try:
            # Try to extract JSON data embedded in the page
            json_data = GoogleMapsParser._extract_json_from_html(html)
            if json_data:
                return GoogleMapsParser._parse_json_data(json_data, place_id)

            # Fallback to HTML parsing if JSON extraction fails
            return GoogleMapsParser._parse_html(html, place_id)

        except Exception as e:
            logger.error(f"Error parsing place data: {e}")
            return None

    @staticmethod
    def _extract_json_from_html(html: str) -> Optional[Dict[str, Any]]:
        """Extract embedded JSON data from HTML."""
        # Google Maps often embeds data in window.APP_INITIALIZATION_STATE or similar
        patterns = [
            r'window\.APP_INITIALIZATION_STATE=(\[.+?\]);',
            r'window\.APP_OPTIONS=(\{.+?\});',
            r'AF_initDataCallback\(\{[^}]+data:(\[.+?\])\}\);',
        ]

        for pattern in patterns:
            match = re.search(pattern, html, re.DOTALL)
            if match:
                try:
                    json_str = match.group(1)
                    return json.loads(json_str)
                except json.JSONDecodeError:
                    continue

        return None

    @staticmethod
    def _parse_json_data(data: Any, place_id: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """
        Parse extracted JSON data.

        Note: Google Maps JSON structure is complex and frequently changes.
        This is a simplified version that extracts common fields.
        """
        result = {}

        # This is a placeholder implementation
        # The actual JSON structure is deeply nested and varies
        # You would need to reverse-engineer the current structure

        if isinstance(data, list) and len(data) > 0:
            # Navigate the nested structure
            # This is highly simplified and would need to be updated
            # based on current Google Maps structure
            pass

        return result if result else None

    @staticmethod
    def _parse_html(html: str, place_id: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """Parse place data from HTML structure."""
        tree = HTMLParser(html)
        data = {}

        try:
            # Extract business name
            name_elem = tree.css_first('h1.DUwDvf')
            if name_elem:
                data['name'] = name_elem.text(strip=True)

            # Extract rating
            rating_elem = tree.css_first('div.F7nice span[aria-label*="star"]')
            if rating_elem:
                rating_text = rating_elem.attributes.get('aria-label', '')
                match = re.search(r'([\d.]+)\s*star', rating_text)
                if match:
                    data['rating'] = float(match.group(1))

            # Extract reviews count
            reviews_elem = tree.css_first('div.F7nice span[aria-label*="review"]')
            if reviews_elem:
                reviews_text = reviews_elem.text(strip=True)
                match = re.search(r'([\d,]+)', reviews_text)
                if match:
                    data['reviews_count'] = int(match.group(1).replace(',', ''))

            # Extract category
            category_elem = tree.css_first('button.DkEaL')
            if category_elem:
                data['category'] = category_elem.text(strip=True)

            # Extract address
            address_elem = tree.css_first('button[data-item-id="address"]')
            if address_elem:
                addr_text = address_elem.css_first('div.Io6YTe')
                if addr_text:
                    data['address'] = addr_text.text(strip=True)

            # Extract phone
            phone_elem = tree.css_first('button[data-item-id*="phone"]')
            if phone_elem:
                phone_text = phone_elem.css_first('div.Io6YTe')
                if phone_text:
                    data['phone'] = phone_text.text(strip=True)

            # Extract website
            website_elem = tree.css_first('a[data-item-id="authority"]')
            if website_elem:
                data['website'] = website_elem.attributes.get('href', '')

            # Extract place ID from URL if not provided
            if not place_id:
                place_id_match = re.search(r'!1s([^!]+)!', html)
                if place_id_match:
                    data['place_id'] = place_id_match.group(1)

            return data if data else None

        except Exception as e:
            logger.error(f"Error parsing HTML: {e}")
            return None

    @staticmethod
    def parse_working_hours(hours_data: Any) -> Optional[WorkingHours]:
        """Parse working hours from various formats."""
        if not hours_data:
            return None

        hours = {}
        days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']

        try:
            if isinstance(hours_data, dict):
                for day in days:
                    if day in hours_data:
                        hours[day] = hours_data[day]
            elif isinstance(hours_data, list):
                for i, day in enumerate(days):
                    if i < len(hours_data):
                        hours[day] = hours_data[i]

            return WorkingHours(**hours) if hours else None

        except Exception as e:
            logger.error(f"Error parsing working hours: {e}")
            return None

    @staticmethod
    def parse_reviews_breakdown(breakdown_data: Any) -> Optional[ReviewsBreakdown]:
        """Parse reviews breakdown by star rating."""
        if not breakdown_data:
            return None

        try:
            if isinstance(breakdown_data, dict):
                return ReviewsBreakdown(
                    score_1=breakdown_data.get('1', 0),
                    score_2=breakdown_data.get('2', 0),
                    score_3=breakdown_data.get('3', 0),
                    score_4=breakdown_data.get('4', 0),
                    score_5=breakdown_data.get('5', 0),
                )
            elif isinstance(breakdown_data, list) and len(breakdown_data) == 5:
                return ReviewsBreakdown(
                    score_1=breakdown_data[0],
                    score_2=breakdown_data[1],
                    score_3=breakdown_data[2],
                    score_4=breakdown_data[3],
                    score_5=breakdown_data[4],
                )
        except Exception as e:
            logger.error(f"Error parsing reviews breakdown: {e}")

        return None

    @staticmethod
    def parse_coordinates(coord_data: Any) -> Optional[Coordinates]:
        """Parse coordinates from various formats."""
        try:
            if isinstance(coord_data, dict):
                lat = coord_data.get('latitude') or coord_data.get('lat')
                lon = coord_data.get('longitude') or coord_data.get('lng') or coord_data.get('lon')
                if lat is not None and lon is not None:
                    return Coordinates(latitude=float(lat), longitude=float(lon))

            elif isinstance(coord_data, (list, tuple)) and len(coord_data) == 2:
                return Coordinates(latitude=float(coord_data[0]), longitude=float(coord_data[1]))

            elif isinstance(coord_data, str):
                # Try parsing "lat,lon" format
                parts = coord_data.split(',')
                if len(parts) == 2:
                    return Coordinates(
                        latitude=float(parts[0].strip()),
                        longitude=float(parts[1].strip())
                    )

        except (ValueError, TypeError) as e:
            logger.error(f"Error parsing coordinates: {e}")

        return None

    @staticmethod
    def parse_business_status(status: Any) -> BusinessStatus:
        """Parse business status."""
        if not status:
            return BusinessStatus.UNKNOWN

        status_str = str(status).upper()

        if 'OPERATIONAL' in status_str or 'OPEN' in status_str:
            return BusinessStatus.OPERATIONAL
        elif 'TEMPORARILY' in status_str or 'TEMP' in status_str:
            return BusinessStatus.TEMPORARILY_CLOSED
        elif 'PERMANENTLY' in status_str or 'CLOSED' in status_str:
            return BusinessStatus.PERMANENTLY_CLOSED

        return BusinessStatus.UNKNOWN

    @staticmethod
    def create_place_from_dict(data: Dict[str, Any]) -> Optional[Place]:
        """
        Create a Place object from a dictionary of parsed data.

        Args:
            data: Dictionary containing place data

        Returns:
            Place object or None if required fields are missing
        """
        try:
            # Required fields
            if not data.get('name') or not data.get('place_id'):
                logger.warning("Missing required fields: name or place_id")
                return None

            # Parse coordinates
            coords = None
            if 'coordinates' in data:
                coords = GoogleMapsParser.parse_coordinates(data['coordinates'])
            elif 'latitude' in data and 'longitude' in data:
                coords = Coordinates(
                    latitude=data['latitude'],
                    longitude=data['longitude']
                )

            if not coords:
                # Try to extract from address or other fields
                logger.warning("No coordinates found for place")
                coords = Coordinates(latitude=0.0, longitude=0.0)  # Placeholder

            # Parse working hours
            working_hours = None
            if 'working_hours' in data:
                working_hours = GoogleMapsParser.parse_working_hours(data['working_hours'])

            # Parse reviews breakdown
            reviews_breakdown = None
            if 'reviews_breakdown' in data:
                reviews_breakdown = GoogleMapsParser.parse_reviews_breakdown(data['reviews_breakdown'])

            # Parse owner
            owner = None
            if 'owner' in data and isinstance(data['owner'], dict):
                owner = Owner(**data['owner'])

            # Build Place object
            place_data = {
                'name': data['name'],
                'place_id': data['place_id'],
                'google_id': data.get('google_id'),
                'cid': data.get('cid'),
                'kgmid': data.get('kgmid'),
                'address': data.get('address', ''),
                'street': data.get('street'),
                'city': data.get('city'),
                'state': data.get('state'),
                'postal_code': data.get('postal_code'),
                'country': data.get('country'),
                'country_code': data.get('country_code'),
                'coordinates': coords,
                'timezone': data.get('timezone'),
                'plus_code': data.get('plus_code'),
                'located_in': data.get('located_in'),
                'phone': data.get('phone'),
                'website': data.get('website'),
                'category': data.get('category', 'Unknown'),
                'subtypes': data.get('subtypes', []),
                'description': data.get('description'),
                'rating': data.get('rating'),
                'reviews_count': data.get('reviews_count', 0),
                'reviews_breakdown': reviews_breakdown,
                'reviews_url': data.get('reviews_url'),
                'price_range': data.get('price_range'),
                'service_area': data.get('service_area'),
                'business_status': GoogleMapsParser.parse_business_status(data.get('business_status')),
                'verified': data.get('verified', False),
                'working_hours': working_hours,
                'popular_times': data.get('popular_times', []),
                'typical_time_spent': data.get('typical_time_spent'),
                'photo_url': data.get('photo_url'),
                'photos_count': data.get('photos_count', 0),
                'logo_url': data.get('logo_url'),
                'street_view_url': data.get('street_view_url'),
                'maps_url': data.get('maps_url', f"https://www.google.com/maps/place/?q=place_id:{data['place_id']}"),
                'menu_link': data.get('menu_link'),
                'reservation_links': data.get('reservation_links', []),
                'order_links': data.get('order_links', []),
                'booking_link': data.get('booking_link'),
                'owner': owner,
                'attributes': data.get('attributes', {}),
                'scraped_at': datetime.utcnow(),
            }

            return Place(**place_data)

        except Exception as e:
            logger.error(f"Error creating Place object: {e}")
            return None
