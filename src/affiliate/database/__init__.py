"""Affiliate program database and research."""

from .programs import get_all_programs, get_program_by_name
from .research import search_programs, get_trending_programs
from .comparator import compare_programs

__all__ = [
    "get_all_programs",
    "get_program_by_name",
    "search_programs",
    "get_trending_programs",
    "compare_programs",
]
