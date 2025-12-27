"""Search query handling for Google Maps."""

from typing import Optional, List, Tuple
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class SearchQuery:
    """Represents a search query for Google Maps."""

    query: str
    location: Optional[str] = None
    bounds: Optional[Tuple[Tuple[float, float], Tuple[float, float]]] = None
    language: str = "en"
    region: str = "us"

    def to_url_params(self) -> str:
        """Convert search query to URL parameters."""
        if self.location:
            search_text = f"{self.query} {self.location}"
        else:
            search_text = self.query

        # URL encode the search text
        from urllib.parse import quote_plus
        return quote_plus(search_text)

    def __str__(self) -> str:
        """String representation of the query."""
        if self.location:
            return f"{self.query} in {self.location}"
        return self.query


class SearchQueryBuilder:
    """Builder for constructing search queries."""

    def __init__(self):
        """Initialize the builder."""
        self._query: Optional[str] = None
        self._location: Optional[str] = None
        self._bounds: Optional[Tuple[Tuple[float, float], Tuple[float, float]]] = None
        self._language: str = "en"
        self._region: str = "us"

    def with_query(self, query: str) -> 'SearchQueryBuilder':
        """Set the search query."""
        self._query = query
        return self

    def with_location(self, location: str) -> 'SearchQueryBuilder':
        """Set the location."""
        self._location = location
        return self

    def with_bounds(
        self,
        min_lat: float,
        min_lon: float,
        max_lat: float,
        max_lon: float
    ) -> 'SearchQueryBuilder':
        """Set geographic bounds."""
        self._bounds = ((min_lat, min_lon), (max_lat, max_lon))
        return self

    def with_language(self, language: str) -> 'SearchQueryBuilder':
        """Set the language."""
        self._language = language
        return self

    def with_region(self, region: str) -> 'SearchQueryBuilder':
        """Set the region."""
        self._region = region
        return self

    def build(self) -> SearchQuery:
        """Build the search query."""
        if not self._query:
            raise ValueError("Query is required")

        return SearchQuery(
            query=self._query,
            location=self._location,
            bounds=self._bounds,
            language=self._language,
            region=self._region
        )


def parse_bulk_queries(filepath: str) -> List[SearchQuery]:
    """
    Parse queries from a file.

    Supports CSV and TXT formats:
    - CSV: query,location
    - TXT: one query per line (optionally with location separated by |)

    Args:
        filepath: Path to the file containing queries

    Returns:
        List of SearchQuery objects
    """
    queries = []

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        # Determine format
        is_csv = filepath.endswith('.csv')

        for i, line in enumerate(lines, 1):
            line = line.strip()
            if not line or line.startswith('#'):
                continue

            try:
                if is_csv:
                    # Skip header row
                    if i == 1 and ',' in line and 'query' in line.lower():
                        continue

                    parts = [p.strip() for p in line.split(',')]
                    query = parts[0]
                    location = parts[1] if len(parts) > 1 else None
                else:
                    # TXT format: query|location or just query
                    if '|' in line:
                        parts = [p.strip() for p in line.split('|')]
                        query = parts[0]
                        location = parts[1] if len(parts) > 1 else None
                    else:
                        query = line
                        location = None

                if query:
                    queries.append(SearchQuery(query=query, location=location))

            except Exception as e:
                logger.warning(f"Error parsing line {i}: {line}. Error: {e}")
                continue

        logger.info(f"Loaded {len(queries)} queries from {filepath}")

    except FileNotFoundError:
        logger.error(f"File not found: {filepath}")
    except Exception as e:
        logger.error(f"Error reading bulk queries: {e}")

    return queries
