"""Ad copy generator - creates compliant ad variations."""

import random
from typing import List, Dict
from ..models import (
    AffiliateProgram,
    AdVariation,
    HookType,
    ComplianceStatus,
    AdFormat,
    AdCopy,
    AdPlatform
)
from ..templates import get_hooks, get_headlines, get_descriptions
from ..analyzers import check_compliance


def generate_ad_variations(
    program: AffiliateProgram,
    count: int = 5,
    angle: str = None
) -> List[AdVariation]:
    """
    Generate multiple ad copy variations for a program.

    Args:
        program: Affiliate program to promote
        count: Number of variations to generate
        angle: Optional marketing angle override

    Returns:
        List of AdVariation objects with compliance checks
    """
    variations = []
    hook_types = list(HookType)

    # Determine best angles for this program
    if not angle:
        angle = program.recommended_angles[0] if program.recommended_angles else f"{program.name} promotion"

    # Generate variations with different hook types
    for i in range(count):
        hook_type = hook_types[i % len(hook_types)]

        # Get hook for this type
        hooks = get_hooks(program.vertical, hook_type, count=3)
        hook = random.choice(hooks) if hooks else f"Discover {program.name}"

        # Customize hook with program info
        hook = _customize_hook(hook, program)

        # Build primary text using problem-solution framework
        primary_text = _build_primary_text(hook, program, angle, hook_type)

        # Generate headline and description
        headline = _generate_headline(program, angle)
        description = _generate_description(program)

        # Choose CTA
        cta = _choose_cta(program, hook_type)

        # Check compliance
        compliance_status, compliance_notes = check_compliance(program, primary_text)

        variation = AdVariation(
            primary_text=primary_text,
            headline=headline,
            description=description,
            cta_button=cta,
            hook_type=hook_type,
            angle=angle,
            compliance_status=compliance_status,
            compliance_notes=compliance_notes
        )

        variations.append(variation)

    return variations


def _customize_hook(hook: str, program: AffiliateProgram) -> str:
    """Customize a hook template with program-specific details."""
    replacements = {
        "{product}": program.name,
        "{category}": _get_category_name(program),
        "{task}": _get_task_description(program),
    }

    for placeholder, value in replacements.items():
        if placeholder in hook:
            hook = hook.replace(placeholder, value)

    return hook


def _get_category_name(program: AffiliateProgram) -> str:
    """Get category name for the program."""
    # Extract from program name or description
    keywords = {
        "email": "email marketing",
        "crm": "CRM",
        "seo": "SEO",
        "project": "project management",
        "trading": "trading platform",
        "invest": "investing app",
        "crypto": "crypto exchange",
        "wallet": "crypto wallet",
    }

    name_lower = program.name.lower()
    desc_lower = (program.description or "").lower()

    for keyword, category in keywords.items():
        if keyword in name_lower or keyword in desc_lower:
            return category

    return "tool"


def _get_task_description(program: AffiliateProgram) -> str:
    """Get task description for the program."""
    task_map = {
        "email": "email campaigns",
        "crm": "customer management",
        "seo": "SEO research",
        "project": "project tracking",
        "trading": "trading",
        "invest": "investing",
    }

    name_lower = program.name.lower()

    for keyword, task in task_map.items():
        if keyword in name_lower:
            return task

    return "work"


def _build_primary_text(
    hook: str,
    program: AffiliateProgram,
    angle: str,
    hook_type: HookType
) -> str:
    """Build primary ad text using a framework."""
    if hook_type == HookType.PROBLEM:
        return _build_problem_solution(hook, program, angle)
    elif hook_type == HookType.STORY:
        return _build_story_based(hook, program, angle)
    elif hook_type == HookType.EDUCATIONAL:
        return _build_educational(hook, program, angle)
    elif hook_type == HookType.SOCIAL_PROOF:
        return _build_social_proof(hook, program, angle)
    else:  # CURIOSITY or CONTRARIAN
        return _build_curiosity(hook, program, angle)


def _build_problem_solution(hook: str, program: AffiliateProgram, angle: str) -> str:
    """Build using problem-solution framework."""
    problem = f"Managing {_get_task_description(program)} shouldn't feel like a full-time job."
    agitate = f"But most {_get_category_name(program)}s are either too complex or too limited."
    solution = f"That's why I switched to {program.name}."
    benefit = f"Simple enough to start today. Powerful enough to scale with you."
    cta = f"See why thousands chose {program.name} ↓"

    return f"{hook}\n\n{problem}\n\n{agitate}\n\n{solution}\n\n{benefit}\n\n{cta}"


def _build_story_based(hook: str, program: AffiliateProgram, angle: str) -> str:
    """Build using story framework."""
    background = f"I tried everything to improve my {_get_task_description(program)}."
    turning_point = f"Then I discovered {program.name}."
    transformation = f"Now I actually look forward to {_get_task_description(program)}."
    invitation = f"If you're in the same boat, this might help you too."

    return f"{hook}\n\n{background}\n\n{turning_point}\n\n{transformation}\n\n{invitation}"


def _build_educational(hook: str, program: AffiliateProgram, angle: str) -> str:
    """Build using educational framework."""
    insight = f"The best {_get_category_name(program)}s have three things:\n→ Easy to set up\n→ Powerful features\n→ Fair pricing"
    context = f"Most tools only nail one or two."
    resource = f"{program.name} is one of the few that gets all three right."
    cta = "Here's what makes it different ↓"

    return f"{hook}\n\n{insight}\n\n{context}\n\n{resource}\n\n{cta}"


def _build_social_proof(hook: str, program: AffiliateProgram, angle: str) -> str:
    """Build using social proof framework."""
    context = f"They're using {program.name} for {angle}."
    result = "And they're not looking back."
    relatability = f"If you're still struggling with {_get_task_description(program)}, maybe it's time for a change."
    cta = f"See what {program.name} can do ↓"

    return f"{hook}\n\n{context}\n\n{result}\n\n{relatability}\n\n{cta}"


def _build_curiosity(hook: str, program: AffiliateProgram, angle: str) -> str:
    """Build using curiosity framework."""
    tease = f"It changed how I think about {_get_category_name(program)}s."
    reveal = f"{program.name} does one thing differently:"
    benefit = f"It's built for real people, not just power users."
    cta = "Try it yourself ↓"

    return f"{hook}\n\n{tease}\n\n{reveal}\n\n{benefit}\n\n{cta}"


def _generate_headline(program: AffiliateProgram, angle: str) -> str:
    """Generate headline for the ad."""
    templates = [
        f"{program.name} - {_get_category_name(program).title()} That Works",
        f"Finally, {_get_category_name(program).title()} Made Simple",
        f"The {_get_category_name(program).title()} Teams Actually Use",
        f"Join Thousands Using {program.name}",
        f"Start With {program.name} Today",
    ]

    return random.choice(templates)[:40]  # Max 40 chars


def _generate_description(program: AffiliateProgram) -> str:
    """Generate description for the ad."""
    templates = [
        "Free trial • No credit card",
        "Trusted by thousands",
        "Start in minutes",
        "Cancel anytime",
        f"{program.cookie_duration}-day free trial",
    ]

    return random.choice(templates)[:30]  # Max 30 chars


def _choose_cta(program: AffiliateProgram, hook_type: HookType) -> str:
    """Choose appropriate CTA button text."""
    if hook_type == HookType.EDUCATIONAL:
        return "Learn More"
    elif hook_type == HookType.SOCIAL_PROOF:
        return "Get Started"
    else:
        return random.choice(["Learn More", "Sign Up", "Get Started", "Try Free"])
