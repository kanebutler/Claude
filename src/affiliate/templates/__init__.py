"""Template libraries for content generation."""

from .hooks import get_hooks, HookLibrary
from .headlines import get_headlines, get_descriptions, HeadlineLibrary
from .copy_frameworks import get_copy_framework, CopyFrameworkLibrary

__all__ = [
    "get_hooks",
    "HookLibrary",
    "get_headlines",
    "get_descriptions",
    "HeadlineLibrary",
    "get_copy_framework",
    "CopyFrameworkLibrary",
]
