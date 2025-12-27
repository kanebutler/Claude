"""Compliance checking for ad platforms."""

from typing import List, Dict
from ..models import AffiliateProgram, ComplianceStatus, AdPlatform, ProgramVertical


# Prohibited phrases for Meta ads by vertical
PROHIBITED_PHRASES = {
    ProgramVertical.FINANCE: [
        "make $", "earn $", "guaranteed returns", "get rich", "passive income",
        "financial freedom guaranteed", "risk-free", "100% profit", "double your money",
        "before and after" # for financial comparisons
    ],
    ProgramVertical.CRYPTO: [
        "to the moon", "guaranteed gains", "price will", "buy now before",
        "get rich", "100x returns", "lambos", "moon", "price prediction",
        "this will explode"
    ],
    ProgramVertical.SAAS: [
        "100% guaranteed", "absolutely free forever", "never pay again",
        "delete all competitors"  # disparagement
    ]
}

# Required disclaimers
REQUIRED_DISCLAIMERS = {
    ProgramVertical.FINANCE: [
        "Investment disclaimer or risk warning",
        "Not financial advice statement",
        "FDIC insurance disclosure (if applicable)"
    ],
    ProgramVertical.CRYPTO: [
        "Cryptocurrency risk disclaimer",
        "Not financial advice",
        "Volatility warning"
    ],
    ProgramVertical.SAAS: []
}


def check_compliance(
    program: AffiliateProgram,
    ad_content: str,
    platform: AdPlatform = AdPlatform.META
) -> tuple[ComplianceStatus, List[str]]:
    """
    Check ad content for platform compliance.

    Args:
        program: Affiliate program
        ad_content: Ad text/content to check
        platform: Ad platform (default: Meta)

    Returns:
        Tuple of (ComplianceStatus, list of issues/notes)
    """
    issues = []
    warnings = []

    # Convert content to lowercase for checking
    content_lower = ad_content.lower()

    # Check for prohibited phrases
    prohibited = PROHIBITED_PHRASES.get(program.vertical, [])
    for phrase in prohibited:
        if phrase.lower() in content_lower:
            issues.append(f"PROHIBITED: Contains '{phrase}' - will be rejected")

    # Check for Meta-specific restrictions
    if platform == AdPlatform.META:
        meta_issues = _check_meta_specific(program, content_lower)
        issues.extend(meta_issues)

    # Check Special Ad Category requirements
    if program.vertical in [ProgramVertical.FINANCE, ProgramVertical.CRYPTO]:
        warnings.append("⚠️ Must use Special Ad Category for Financial Services")

    # Check for required disclaimers
    required = REQUIRED_DISCLAIMERS.get(program.vertical, [])
    for disclaimer in required:
        warnings.append(f"⚠️ Ensure landing page includes: {disclaimer}")

    # Check age targeting
    if program.vertical in [ProgramVertical.FINANCE, ProgramVertical.CRYPTO]:
        warnings.append("⚠️ Age targeting must be 18+ minimum")

    # Additional program-specific restrictions
    if program.meta_restrictions:
        for restriction in program.meta_restrictions:
            warnings.append(f"⚠️ {restriction}")

    # Determine status
    if issues:
        status = ComplianceStatus.REJECTED
        notes = issues + warnings
    elif warnings:
        status = ComplianceStatus.WARNING
        notes = warnings
    else:
        status = ComplianceStatus.APPROVED
        notes = ["✅ No compliance issues detected"]

    return status, notes


def _check_meta_specific(program: AffiliateProgram, content: str) -> List[str]:
    """Check Meta-specific compliance rules."""
    issues = []

    # Income claims
    income_indicators = ["$", "income", "salary", "per month", "per day", "per week"]
    claim_words = ["make", "earn", "revenue", "profit"]

    has_income = any(ind in content for ind in income_indicators)
    has_claim = any(word in content for word in claim_words)

    if has_income and has_claim:
        issues.append("PROHIBITED: Appears to make income claims - not allowed for Finance/Crypto")

    # Urgency/scarcity tactics
    urgency_phrases = [
        "last chance", "ending soon", "limited spots", "only X left",
        "today only", "expires", "hurry", "act now", "don't miss"
    ]
    urgency_count = sum(1 for phrase in urgency_phrases if phrase in content)

    if urgency_count >= 2:
        issues.append("WARNING: Heavy urgency language may be flagged as clickbait")

    # Sensationalism
    sensational = ["shocking", "secret", "they don't want you to know", "banned", "exposed"]
    if any(word in content for word in sensational):
        issues.append("WARNING: Sensational language may reduce approval rate")

    # Before/after claims
    if "before" in content and "after" in content:
        if program.vertical in [ProgramVertical.FINANCE, ProgramVertical.CRYPTO]:
            issues.append("PROHIBITED: Before/after financial comparisons not allowed")

    return issues


def get_compliance_tips(program: AffiliateProgram, platform: AdPlatform = AdPlatform.META) -> List[str]:
    """
    Get platform-specific compliance tips for a program.

    Args:
        program: Affiliate program
        platform: Ad platform

    Returns:
        List of compliance tips
    """
    tips = []

    # General Meta tips
    if platform == AdPlatform.META:
        tips.append("✓ Use Educational angles ('How to...', 'Learn about...')")
        tips.append("✓ Focus on features/benefits, not outcomes")
        tips.append("✓ Include clear disclaimers on landing page")
        tips.append("✓ Ensure landing page matches ad claims exactly")

    # Vertical-specific tips
    if program.vertical == ProgramVertical.FINANCE:
        tips.extend([
            "✓ Use 'Learn about investing' vs 'Make money investing'",
            "✓ Emphasize security, ease-of-use, educational value",
            "✓ Include risk disclaimers and 'not financial advice'",
            "✓ Avoid any before/after financial scenarios",
            "✓ Test with 'Special Ad Category: Financial Products and Services'"
        ])
    elif program.vertical == ProgramVertical.CRYPTO:
        tips.extend([
            "✓ Focus on education: 'Understanding crypto', 'How blockchain works'",
            "✓ Emphasize security and safety features",
            "✓ NEVER predict prices or returns",
            "✓ Position as tools/resources, not investments",
            "✓ Be prepared for high rejection rates - crypto is heavily restricted"
        ])
    elif program.vertical == ProgramVertical.SAAS:
        tips.extend([
            "✓ Highlight productivity gains and time savings",
            "✓ Use case studies and testimonials (without income claims)",
            "✓ Show before/after workflows (process improvements OK)",
            "✓ Emphasize free trials and money-back guarantees"
        ])

    # Compliance level tips
    from ..models import ComplianceLevel
    if program.meta_compliance == ComplianceLevel.RED:
        tips.append("⚠️ WARNING: This program is VERY difficult to advertise on Meta - consider alternative platforms")
    elif program.meta_compliance == ComplianceLevel.YELLOW:
        tips.append("⚠️ CAUTION: Extra care needed with ad copy - review Meta policies thoroughly")

    return tips
