"""Copy framework templates for ad generation."""

from typing import Dict
from pydantic import BaseModel


class CopyFramework(BaseModel):
    """A copywriting framework template."""
    name: str
    description: str
    structure: Dict[str, str]
    best_for: str


class CopyFrameworkLibrary:
    """Library of proven copy frameworks."""

    PROBLEM_SOLUTION = CopyFramework(
        name="Problem-Solution",
        description="Start with problem, agitate, then present solution",
        structure={
            "hook": "[1 line that stops scroll]",
            "problem": "[2-3 lines describing pain point]",
            "agitate": "[What happens if they don't solve it]",
            "solution": "[Introduce product as answer]",
            "benefit": "[1-2 key outcomes]",
            "cta": "[Soft call to action]"
        },
        best_for="Cold traffic who may not know they have the problem"
    )

    STORY_BASED = CopyFramework(
        name="Story-Based",
        description="Personal story that leads to discovery",
        structure={
            "personal_hook": "[Start mid-story]",
            "background": "[Quick context]",
            "turning_point": "[Discovery moment]",
            "transformation": "[Before/after state - NO income claims for finance/crypto]",
            "invitation": "[Invite reader to same journey]"
        },
        best_for="Warm traffic, building emotional connection"
    )

    EDUCATIONAL = CopyFramework(
        name="Educational",
        description="Provide value first, introduce product naturally",
        structure={
            "question_hook": "[Something they're curious about]",
            "insight": "[Provide actual value]",
            "context": "[Why this matters now]",
            "resource": "[What you're offering]",
            "cta": "[Low-friction next step]"
        },
        best_for="Crypto/finance compliance, building authority"
    )

    SOCIAL_PROOF = CopyFramework(
        name="Social Proof",
        description="Lead with proof, build FOMO",
        structure={
            "proof_hook": "[Number or testimonial lead]",
            "context": "[Who uses this]",
            "specific_result": "[What they achieved - compliant]",
            "relatability": "[If you're like them...]",
            "cta": "[Join the group]"
        },
        best_for="Retargeting, bottom-funnel conversions"
    )

    OBJECTION_HANDLER = CopyFramework(
        name="Objection Handler",
        description="Address concerns head-on",
        structure={
            "objection": "[State it directly]",
            "empathy": "[Validate the concern]",
            "reframe": "[New perspective]",
            "proof": "[Evidence it's addressed]",
            "cta": "[Low-risk next step]"
        },
        best_for="Bottom-funnel, addressing specific hesitations"
    )

    @classmethod
    def get_framework(cls, name: str) -> CopyFramework:
        """Get a specific framework by name."""
        frameworks = {
            "problem-solution": cls.PROBLEM_SOLUTION,
            "story": cls.STORY_BASED,
            "educational": cls.EDUCATIONAL,
            "social-proof": cls.SOCIAL_PROOF,
            "objection": cls.OBJECTION_HANDLER,
        }
        return frameworks.get(name.lower(), cls.PROBLEM_SOLUTION)

    @classmethod
    def get_all_frameworks(cls) -> Dict[str, CopyFramework]:
        """Get all available frameworks."""
        return {
            "problem-solution": cls.PROBLEM_SOLUTION,
            "story": cls.STORY_BASED,
            "educational": cls.EDUCATIONAL,
            "social-proof": cls.SOCIAL_PROOF,
            "objection": cls.OBJECTION_HANDLER,
        }


def get_copy_framework(name: str) -> CopyFramework:
    """Convenience function to get a framework."""
    return CopyFrameworkLibrary.get_framework(name)
