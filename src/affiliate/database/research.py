"""Program research and filtering engine."""

from typing import List, Optional
from ..models import AffiliateProgram, ProgramSearchFilters, ProgramVertical
from .programs import get_all_programs


def search_programs(
    filters: Optional[ProgramSearchFilters] = None,
    keyword: Optional[str] = None
) -> List[AffiliateProgram]:
    """
    Search for affiliate programs based on filters and keywords.

    Args:
        filters: Optional search filters
        keyword: Optional keyword to search in name/description

    Returns:
        List of matching programs
    """
    programs = get_all_programs()

    # Keyword search
    if keyword:
        keyword_lower = keyword.lower()
        programs = [
            p for p in programs
            if keyword_lower in p.name.lower() or
            (p.description and keyword_lower in p.description.lower())
        ]

    # Apply filters
    if filters:
        if filters.vertical:
            programs = [p for p in programs if p.vertical == filters.vertical]

        if filters.commission_type:
            programs = [p for p in programs if p.commission_type == filters.commission_type]

        if filters.min_cookie_duration:
            programs = [p for p in programs if p.cookie_duration >= filters.min_cookie_duration]

        if filters.min_epc and filters.min_epc > 0:
            programs = [p for p in programs if p.epc and p.epc >= filters.min_epc]

        if filters.meta_compliance:
            programs = [p for p in programs if p.meta_compliance in filters.meta_compliance]

        if filters.regions:
            programs = [
                p for p in programs
                if any(region in p.regions or "Global" in p.regions for region in filters.regions)
            ]

    return programs


def get_trending_programs() -> List[AffiliateProgram]:
    """
    Get currently trending/recommended programs.

    Returns:
        List of trending programs (sorted by EPC)
    """
    programs = get_all_programs()

    # Filter to programs with EPC data
    programs_with_epc = [p for p in programs if p.epc]

    # Sort by EPC (descending)
    sorted_programs = sorted(programs_with_epc, key=lambda p: p.epc or 0, reverse=True)

    # Return top 10
    return sorted_programs[:10]


def get_programs_by_vertical(vertical: ProgramVertical) -> List[AffiliateProgram]:
    """
    Get all programs for a specific vertical.

    Args:
        vertical: Program vertical (SAAS, FINANCE, CRYPTO)

    Returns:
        List of programs in that vertical
    """
    filters = ProgramSearchFilters(vertical=vertical)
    return search_programs(filters)


def get_best_roi_programs(min_epc: float = 5.0) -> List[AffiliateProgram]:
    """
    Get programs with best ROI potential (high EPC).

    Args:
        min_epc: Minimum EPC threshold

    Returns:
        List of high-performing programs
    """
    filters = ProgramSearchFilters(min_epc=min_epc)
    programs = search_programs(filters)
    return sorted(programs, key=lambda p: p.epc or 0, reverse=True)


def get_beginner_friendly_programs() -> List[AffiliateProgram]:
    """
    Get programs that are beginner-friendly (Green compliance, established brands).

    Returns:
        List of beginner-friendly programs
    """
    from ..models import ComplianceLevel

    filters = ProgramSearchFilters(meta_compliance=[ComplianceLevel.GREEN])
    return search_programs(filters)
