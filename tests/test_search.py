"""Tests for search functionality."""

import pytest
from src.scraper.search import SearchQuery, SearchQueryBuilder, parse_bulk_queries
from pathlib import Path


def test_search_query_creation():
    """Test SearchQuery creation."""
    query = SearchQuery(query="restaurants", location="New York, NY")

    assert query.query == "restaurants"
    assert query.location == "New York, NY"
    assert str(query) == "restaurants in New York, NY"


def test_search_query_builder():
    """Test SearchQueryBuilder."""
    query = (
        SearchQueryBuilder()
        .with_query("hotels")
        .with_location("Los Angeles")
        .with_language("en")
        .build()
    )

    assert query.query == "hotels"
    assert query.location == "Los Angeles"
    assert query.language == "en"


def test_search_query_builder_missing_query():
    """Test builder validation."""
    builder = SearchQueryBuilder().with_location("NYC")

    with pytest.raises(ValueError):
        builder.build()


def test_search_query_url_params():
    """Test URL parameter generation."""
    query = SearchQuery(query="pizza", location="Brooklyn")
    params = query.to_url_params()

    assert "pizza" in params
    assert "Brooklyn" in params
