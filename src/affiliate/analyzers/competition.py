"""Competition analysis for affiliate programs."""

from typing import List
from ..models import (
    AffiliateProgram,
    CompetitionAnalysis,
    CompetitionLevel,
    ProgramVertical
)


# Competition levels by program (based on market saturation)
COMPETITION_DATA = {
    # SaaS - generally moderate competition
    "Moosend": CompetitionLevel.LOW,
    "AWeber": CompetitionLevel.MEDIUM,
    "HubSpot": CompetitionLevel.HIGH,
    "Pipedrive": CompetitionLevel.MEDIUM,
    "Semrush": CompetitionLevel.HIGH,
    "Ahrefs": CompetitionLevel.HIGH,
    "ClickUp": CompetitionLevel.MEDIUM,
    "Notion": CompetitionLevel.HIGH,

    # Finance - high competition
    "eToro": CompetitionLevel.HIGH,
    "Robinhood": CompetitionLevel.HIGH,
    "PU Prime": CompetitionLevel.MEDIUM,
    "Vantage": CompetitionLevel.MEDIUM,
    "Acorns": CompetitionLevel.MEDIUM,
    "Personal Capital": CompetitionLevel.MEDIUM,
    "Chime": CompetitionLevel.HIGH,
    "SoFi": CompetitionLevel.HIGH,

    # Crypto - very high competition
    "Binance": CompetitionLevel.HIGH,
    "MEXC": CompetitionLevel.MEDIUM,
    "Bybit": CompetitionLevel.HIGH,
    "Coinbase": CompetitionLevel.HIGH,
    "Kraken": CompetitionLevel.MEDIUM,
    "Ledger": CompetitionLevel.LOW,  # Hardware = less competition
    "Zengo": CompetitionLevel.LOW,
    "CoinLedger": CompetitionLevel.LOW,  # Tax software niche
}


def analyze_competition(
    program: AffiliateProgram,
    region: str = "United States"
) -> CompetitionAnalysis:
    """
    Analyze competition level for an affiliate program.

    Args:
        program: Affiliate program to analyze
        region: Geographic region

    Returns:
        CompetitionAnalysis with recommendations
    """
    # Get competition level
    competition_level = COMPETITION_DATA.get(program.name, CompetitionLevel.MEDIUM)

    # Estimate CPM based on competition
    estimated_cpm = _estimate_cpm_range(program, competition_level)

    # Identify saturated angles
    saturated_angles = _get_saturated_angles(program, competition_level)

    # Identify opportunity angles
    opportunity_angles = _get_opportunity_angles(program, competition_level)

    # Generate strategy recommendation
    strategy = _generate_strategy(program, competition_level)

    # Estimate budget needed
    budget_needed = _estimate_budget_needed(competition_level)

    return CompetitionAnalysis(
        program_name=program.name,
        region=region,
        competition_level=competition_level,
        estimated_cpm=estimated_cpm,
        saturated_angles=saturated_angles,
        opportunity_angles=opportunity_angles,
        recommended_strategy=strategy,
        estimated_budget_needed=budget_needed
    )


def _estimate_cpm_range(program: AffiliateProgram, competition: CompetitionLevel) -> str:
    """Estimate CPM range based on vertical and competition."""
    # Base CPM by vertical
    base_cpm = {
        ProgramVertical.SAAS: 10,
        ProgramVertical.FINANCE: 15,
        ProgramVertical.CRYPTO: 16
    }

    base = base_cpm.get(program.vertical, 12)

    # Adjust for competition
    if competition == CompetitionLevel.LOW:
        return f"${base-3}-${base+2}"
    elif competition == CompetitionLevel.MEDIUM:
        return f"${base-1}-${base+4}"
    else:  # HIGH
        return f"${base+2}-${base+8}"


def _get_saturated_angles(program: AffiliateProgram, competition: CompetitionLevel) -> List[str]:
    """Identify oversaturated marketing angles to avoid."""
    saturated = []

    if program.vertical == ProgramVertical.SAAS:
        if competition in [CompetitionLevel.MEDIUM, CompetitionLevel.HIGH]:
            saturated.extend([
                "Generic 'best tool' claims",
                "Simple feature comparisons",
                "Price-focused positioning only"
            ])
        if competition == CompetitionLevel.HIGH:
            saturated.extend([
                "General productivity messaging",
                "Broad audience targeting",
                "Direct competitor call-outs"
            ])

    elif program.vertical == ProgramVertical.FINANCE:
        saturated.extend([
            "'Get started investing' (too generic)",
            "Commission-free trading (everyone says it)",
            "Mobile app convenience (table stakes)"
        ])
        if competition == CompetitionLevel.HIGH:
            saturated.extend([
                "Beginner-focused general content",
                "App comparison listicles",
                "Generic 'build wealth' messaging"
            ])

    elif program.vertical == ProgramVertical.CRYPTO:
        saturated.extend([
            "'Buy Bitcoin easily' (oversaturated)",
            "Generic crypto for beginners content",
            "Exchange fee comparisons only",
            "Trading volume bragging"
        ])
        if competition == CompetitionLevel.HIGH:
            saturated.extend([
                "General crypto education",
                "Broad retail investor targeting",
                "Meme-based marketing"
            ])

    return saturated


def _get_opportunity_angles(program: AffiliateProgram, competition: CompetitionLevel) -> List[str]:
    """Identify underutilized opportunity angles."""
    opportunities = []

    if program.vertical == ProgramVertical.SAAS:
        opportunities.extend([
            "Hyper-specific use case stories (e.g., 'For Shopify store owners')",
            "Integration-focused content ('Works with X')",
            "Team/role-specific positioning",
            "Time-to-value content ('Set up in 5 minutes')"
        ])
        if competition == CompetitionLevel.LOW:
            opportunities.append("Direct feature education - low-cost broad reach")

    elif program.vertical == ProgramVertical.FINANCE:
        opportunities.extend([
            "Specific life stage targeting (e.g., '30s career professionals')",
            "Tax-advantage education (legal, informational)",
            "Financial literacy courses leading to tool",
            "Niche audience focus (e.g., 'freelancers', 'parents')"
        ])
        if program.name in ["Personal Capital", "Acorns"]:
            opportunities.append("Retirement planning content (less saturated)")

    elif program.vertical == ProgramVertical.CRYPTO:
        if program.name in ["Ledger", "Zengo", "CoinLedger"]:
            opportunities.extend([
                "Security education angle (less restricted)",
                "Lost crypto horror stories → solution",
                "Tax season urgency (for CoinLedger)",
                "Self-custody education movement"
            ])
        else:
            opportunities.extend([
                "Regulatory update news-jacking",
                "Specific cryptocurrency deep-dives (not Bitcoin)",
                "Geographic-specific content (local regulations)",
                "Advanced trading education for experienced users"
            ])

    return opportunities


def _generate_strategy(program: AffiliateProgram, competition: CompetitionLevel) -> str:
    """Generate recommended competitive strategy."""
    if competition == CompetitionLevel.LOW:
        return (
            "OPPORTUNITY: Low competition means lower CPMs and easier wins. "
            "Use broad targeting with educational content. Test multiple ad formats. "
            "Focus on building awareness and capturing early market share."
        )
    elif competition == CompetitionLevel.MEDIUM:
        return (
            "BALANCED APPROACH: Moderate competition requires differentiation. "
            "Use specific audience targeting and unique angles from opportunities list. "
            "Invest in high-quality creatives. Consider retargeting heavily. "
            "Test niche positioning before scaling broad."
        )
    else:  # HIGH
        return (
            "ADVANCED TACTICS REQUIRED: High competition means expensive CPMs. "
            "MUST differentiate with unique angles - avoid saturated approaches. "
            "Consider alternative platforms (Google, TikTok) if Meta is too expensive. "
            "Hyper-target specific niches. Use UGC and testimonials heavily. "
            "Build email list for remarketing to reduce customer acquisition cost."
        )


def _estimate_budget_needed(competition: CompetitionLevel) -> str:
    """Estimate minimum budget for viable testing."""
    if competition == CompetitionLevel.LOW:
        return "$300-500 for initial testing"
    elif competition == CompetitionLevel.MEDIUM:
        return "$500-1000 for meaningful data"
    else:  # HIGH
        return "$1000-2000 minimum (higher competition = need more data points)"
