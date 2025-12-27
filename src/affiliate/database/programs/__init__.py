"""Program database - all affiliate programs."""

from .saas import SAAS_PROGRAMS
from .finance import FINANCE_PROGRAMS
from .crypto import CRYPTO_PROGRAMS
from typing import List, Optional
from ...models import AffiliateProgram


def get_all_programs() -> List[AffiliateProgram]:
    """Get all programs from all verticals."""
    return SAAS_PROGRAMS + FINANCE_PROGRAMS + CRYPTO_PROGRAMS


def get_program_by_name(name: str) -> Optional[AffiliateProgram]:
    """Get a specific program by name."""
    all_programs = get_all_programs()
    for program in all_programs:
        if program.name.lower() == name.lower():
            return program
    return None


__all__ = [
    "SAAS_PROGRAMS",
    "FINANCE_PROGRAMS",
    "CRYPTO_PROGRAMS",
    "get_all_programs",
    "get_program_by_name",
]
