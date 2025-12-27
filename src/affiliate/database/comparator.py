"""Program comparison engine."""

from typing import Optional
from ..models import AffiliateProgram, ProgramComparison, ComplianceLevel
from .programs import get_program_by_name


def compare_programs(program1_name: str, program2_name: str) -> Optional[ProgramComparison]:
    """
    Compare two affiliate programs side-by-side.

    Args:
        program1_name: Name of first program
        program2_name: Name of second program

    Returns:
        ProgramComparison object or None if programs not found
    """
    program1 = get_program_by_name(program1_name)
    program2 = get_program_by_name(program2_name)

    if not program1 or not program2:
        return None

    # Determine winners for each category
    commission_winner = _determine_commission_winner(program1, program2)
    cookie_winner = program1.name if program1.cookie_duration >= program2.cookie_duration else program2.name
    compliance_winner = _determine_compliance_winner(program1, program2)
    epc_winner = _determine_epc_winner(program1, program2)

    # Generate recommendation
    recommendation, reasoning = _generate_recommendation(
        program1, program2, commission_winner, cookie_winner, compliance_winner, epc_winner
    )

    return ProgramComparison(
        program1=program1,
        program2=program2,
        commission_winner=commission_winner,
        cookie_winner=cookie_winner,
        compliance_winner=compliance_winner,
        epc_winner=epc_winner,
        recommendation=recommendation,
        reasoning=reasoning
    )


def _determine_commission_winner(p1: AffiliateProgram, p2: AffiliateProgram) -> str:
    """Determine which program has better commission structure."""
    # Simple heuristic based on EPC (best proxy for actual earnings)
    if p1.epc and p2.epc:
        return p1.name if p1.epc >= p2.epc else p2.name
    elif p1.epc:
        return p1.name
    elif p2.epc:
        return p2.name
    else:
        return "Tie - insufficient data"


def _determine_compliance_winner(p1: AffiliateProgram, p2: AffiliateProgram) -> str:
    """Determine which program is easier to advertise."""
    compliance_scores = {
        ComplianceLevel.GREEN: 3,
        ComplianceLevel.YELLOW: 2,
        ComplianceLevel.RED: 1
    }

    score1 = compliance_scores.get(p1.meta_compliance, 0)
    score2 = compliance_scores.get(p2.meta_compliance, 0)

    if score1 > score2:
        return p1.name
    elif score2 > score1:
        return p2.name
    else:
        return "Tie"


def _determine_epc_winner(p1: AffiliateProgram, p2: AffiliateProgram) -> Optional[str]:
    """Determine which has better EPC."""
    if p1.epc and p2.epc:
        return p1.name if p1.epc >= p2.epc else p2.name
    elif p1.epc:
        return p1.name
    elif p2.epc:
        return p2.name
    else:
        return None


def _generate_recommendation(
    p1: AffiliateProgram,
    p2: AffiliateProgram,
    commission_winner: str,
    cookie_winner: str,
    compliance_winner: str,
    epc_winner: Optional[str]
) -> tuple[str, str]:
    """Generate overall recommendation and reasoning."""
    # Count wins
    wins = {p1.name: 0, p2.name: 0}

    for winner in [commission_winner, cookie_winner, compliance_winner, epc_winner]:
        if winner and winner != "Tie" and winner != "Tie - insufficient data":
            wins[winner] = wins.get(winner, 0) + 1

    # Determine recommendation
    if wins[p1.name] > wins[p2.name]:
        recommended = p1.name
        reasoning = f"{recommended} wins in more categories: "
    elif wins[p2.name] > wins[p1.name]:
        recommended = p2.name
        reasoning = f"{recommended} wins in more categories: "
    else:
        # It's a tie - use EPC as tiebreaker
        if epc_winner:
            recommended = epc_winner
            reasoning = f"Close match, but {recommended} has better EPC: "
        else:
            recommended = "Depends on your goals"
            reasoning = "Both programs have strengths: "

    # Build detailed reasoning
    strengths = []

    if commission_winner == recommended:
        strengths.append("better commission/EPC")
    if cookie_winner == recommended:
        strengths.append(f"longer cookie duration ({_get_program_by_name(recommended, p1, p2).cookie_duration} days)")
    if compliance_winner == recommended:
        strengths.append("easier to advertise on Meta")

    if strengths:
        reasoning += ", ".join(strengths)
    else:
        # Neither is clearly better
        reasoning = f"{p1.name} is better for {_get_strength(p1)}, while {p2.name} is better for {_get_strength(p2)}."

    return recommended, reasoning


def _get_program_by_name(name: str, p1: AffiliateProgram, p2: AffiliateProgram) -> AffiliateProgram:
    """Helper to get program by name from the two being compared."""
    return p1 if p1.name == name else p2


def _get_strength(program: AffiliateProgram) -> str:
    """Get the main strength of a program."""
    if program.meta_compliance == ComplianceLevel.GREEN:
        return "easier ad approval"
    elif program.cookie_duration >= 90:
        return "long attribution window"
    elif program.epc and program.epc >= 5.0:
        return "high earnings potential"
    else:
        return "specific use cases"
