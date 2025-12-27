"""Core Google Maps scraper implementation."""

import asyncio
import httpx
import logging
from typing import List, Optional, Dict, Any
from urllib.parse import quote_plus
import random

from .models import Place, SearchFilters
from .parser import GoogleMapsParser
from .search import SearchQuery
from ..utils.rate_limiter import RateLimiter
from ..utils.proxy import ProxyManager
from config import settings

logger = logging.getLogger(__name__)


class ScraperException(Exception):
    """Base exception for scraper errors."""
    pass


class RateLimitError(ScraperException):
    """Raised when rate limited by Google."""
    pass


class BlockedError(ScraperException):
    """Raised when IP is blocked."""
    pass


class ParseError(ScraperException):
    """Raised when parsing fails."""
    pass


class NoResultsError(ScraperException):
    """Raised when search returns no results."""
    pass


class InvalidQueryError(ScraperException):
    """Raised when query is invalid."""
    pass


class GoogleMapsScraper:
    """Main scraper class for Google Maps."""

    BASE_URL = "https://www.google.com/maps/search/"
    PLACE_URL = "https://www.google.com/maps/place/"

    def __init__(
        self,
        rate_limiter: Optional[RateLimiter] = None,
        proxy_manager: Optional[ProxyManager] = None,
        user_agent: Optional[str] = None
    ):
        """
        Initialize the scraper.

        Args:
            rate_limiter: Rate limiter for controlling request frequency
            proxy_manager: Proxy manager for rotating proxies
            user_agent: Custom user agent string
        """
        self.rate_limiter = rate_limiter or RateLimiter(
            requests_per_minute=settings.REQUESTS_PER_MINUTE,
            min_delay=settings.DEFAULT_DELAY,
            max_delay=settings.DEFAULT_DELAY + 2
        )
        self.proxy_manager = proxy_manager
        self.user_agent = user_agent or settings.USER_AGENT
        self.parser = GoogleMapsParser()
        self.session: Optional[httpx.AsyncClient] = None

    async def __aenter__(self):
        """Async context manager entry."""
        await self._create_session()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        await self._close_session()

    async def _create_session(self):
        """Create HTTP session."""
        headers = {
            'User-Agent': self.user_agent,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate, br',
            'DNT': '1',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }

        proxy = self.proxy_manager.get_random_proxy() if self.proxy_manager and self.proxy_manager.has_proxies() else None

        self.session = httpx.AsyncClient(
            headers=headers,
            timeout=settings.TIMEOUT,
            follow_redirects=True,
            proxy=proxy
        )

    async def _close_session(self):
        """Close HTTP session."""
        if self.session:
            await self.session.aclose()

    def _get_random_user_agent(self) -> str:
        """Get a random user agent string."""
        user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15',
        ]
        return random.choice(user_agents)

    async def _make_request(self, url: str, retries: int = 0) -> str:
        """
        Make HTTP request with retry logic.

        Args:
            url: URL to request
            retries: Current retry count

        Returns:
            Response HTML content

        Raises:
            RateLimitError: When rate limited
            BlockedError: When blocked
            ScraperException: For other errors
        """
        if not self.session:
            await self._create_session()

        try:
            # Apply rate limiting
            await self.rate_limiter.acquire()

            # Rotate user agent occasionally
            if random.random() < 0.3:
                self.session.headers['User-Agent'] = self._get_random_user_agent()

            logger.debug(f"Requesting: {url}")
            response = await self.session.get(url)

            # Check for rate limiting or blocking
            if response.status_code == 429:
                raise RateLimitError("Rate limited by Google")
            elif response.status_code == 403:
                raise BlockedError("Request blocked by Google")
            elif response.status_code >= 400:
                raise ScraperException(f"HTTP {response.status_code}: {response.text[:100]}")

            return response.text

        except (httpx.TimeoutException, httpx.ConnectError) as e:
            if retries < settings.MAX_RETRIES:
                logger.warning(f"Request failed, retrying ({retries + 1}/{settings.MAX_RETRIES}): {e}")
                await asyncio.sleep(2 ** retries)  # Exponential backoff
                return await self._make_request(url, retries + 1)
            raise ScraperException(f"Request failed after {settings.MAX_RETRIES} retries: {e}")

        except (RateLimitError, BlockedError):
            # If we have proxies, try rotating
            if self.proxy_manager and self.proxy_manager.has_proxies():
                logger.warning("Rotating proxy due to rate limit/block")
                proxy = self.proxy_manager.get_next_proxy()
                self.session = httpx.AsyncClient(
                    headers=self.session.headers,
                    timeout=settings.TIMEOUT,
                    follow_redirects=True,
                    proxy=proxy
                )
                if retries < settings.MAX_RETRIES:
                    return await self._make_request(url, retries + 1)
            raise

    async def search(
        self,
        query: SearchQuery,
        limit: int = 20,
        filters: Optional[SearchFilters] = None
    ) -> List[Place]:
        """
        Search for places on Google Maps.

        Args:
            query: Search query
            limit: Maximum number of results
            filters: Optional filters to apply

        Returns:
            List of Place objects
        """
        logger.info(f"Searching for: {query}")

        try:
            # Build search URL
            search_params = query.to_url_params()
            url = f"{self.BASE_URL}{search_params}"

            # Make request
            html = await self._make_request(url)

            # Parse results
            places = await self._parse_search_results(html, limit)

            # Apply filters if provided
            if filters:
                places = self._apply_filters(places, filters)

            logger.info(f"Found {len(places)} places")
            return places

        except Exception as e:
            logger.error(f"Search failed for {query}: {e}")
            raise

    async def _parse_search_results(self, html: str, limit: int) -> List[Place]:
        """
        Parse search results from HTML.

        This is a simplified implementation. In production, you would:
        1. Extract the list of place IDs from the search results
        2. Make individual requests for each place to get detailed data
        3. Handle pagination to get more results

        Args:
            html: HTML content
            limit: Maximum results to parse

        Returns:
            List of Place objects
        """
        places = []

        # Extract place data from the page
        # This is a placeholder - actual implementation would parse the search results
        # and extract place IDs, then fetch detailed data for each

        # For now, we'll try to extract basic data from the search results page
        place_data = self.parser.extract_place_data(html)

        if place_data:
            place = self.parser.create_place_from_dict(place_data)
            if place:
                places.append(place)

        return places[:limit]

    async def get_place_by_id(self, place_id: str) -> Optional[Place]:
        """
        Get detailed information for a specific place by ID.

        Args:
            place_id: Google Place ID

        Returns:
            Place object or None
        """
        logger.info(f"Fetching place: {place_id}")

        try:
            url = f"{self.PLACE_URL}?q=place_id:{place_id}"
            html = await self._make_request(url)

            place_data = self.parser.extract_place_data(html, place_id)
            if place_data:
                return self.parser.create_place_from_dict(place_data)

            return None

        except Exception as e:
            logger.error(f"Failed to fetch place {place_id}: {e}")
            return None

    async def bulk_search(
        self,
        queries: List[SearchQuery],
        limit_per_query: int = 20,
        filters: Optional[SearchFilters] = None
    ) -> Dict[str, List[Place]]:
        """
        Perform bulk search for multiple queries.

        Args:
            queries: List of search queries
            limit_per_query: Maximum results per query
            filters: Optional filters to apply

        Returns:
            Dictionary mapping query strings to lists of places
        """
        logger.info(f"Bulk search for {len(queries)} queries")

        results = {}

        # Process queries with concurrency limit
        semaphore = asyncio.Semaphore(settings.CONCURRENT_REQUESTS)

        async def search_with_semaphore(q: SearchQuery):
            async with semaphore:
                try:
                    places = await self.search(q, limit_per_query, filters)
                    return str(q), places
                except Exception as e:
                    logger.error(f"Error searching for {q}: {e}")
                    return str(q), []

        tasks = [search_with_semaphore(q) for q in queries]
        completed = await asyncio.gather(*tasks)

        for query_str, places in completed:
            results[query_str] = places

        total_places = sum(len(places) for places in results.values())
        logger.info(f"Bulk search complete: {total_places} total places found")

        return results

    def _apply_filters(self, places: List[Place], filters: SearchFilters) -> List[Place]:
        """Apply filters to a list of places."""
        filtered = places

        if filters.min_rating is not None:
            filtered = [p for p in filtered if p.rating and p.rating >= filters.min_rating]

        if filters.max_rating is not None:
            filtered = [p for p in filtered if p.rating and p.rating <= filters.max_rating]

        if filters.has_website is not None:
            if filters.has_website:
                filtered = [p for p in filtered if p.website]
            else:
                filtered = [p for p in filtered if not p.website]

        if filters.has_phone is not None:
            if filters.has_phone:
                filtered = [p for p in filtered if p.phone]
            else:
                filtered = [p for p in filtered if not p.phone]

        if filters.min_reviews is not None:
            filtered = [p for p in filtered if p.reviews_count >= filters.min_reviews]

        if filters.business_status is not None:
            filtered = [p for p in filtered if p.business_status in filters.business_status]

        logger.info(f"Filtered {len(places)} -> {len(filtered)} places")
        return filtered
