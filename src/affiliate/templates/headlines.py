"""Headline templates library."""

from typing import List
from ..models import ProgramVertical


class HeadlineLibrary:
    """Library of proven headline templates."""

    # Headline templates by intent
    CURIOSITY_HEADLINES = [
        "The {category} tool nobody's talking about",
        "Why {number} {audience} switched to this",
        "The {thing} your {competitor} doesn't want you to see",
        "What happens when you {action}",
        "The {category} secret that changed everything",
    ]

    BENEFIT_HEADLINES = [
        "{Outcome} in {timeframe}",
        "Finally, {category} that {benefit}",
        "{Action} without {pain_point}",
        "The easier way to {desired_outcome}",
        "{Benefit} - No {pain_point}",
        "Get {result} faster with {product}",
    ]

    SOCIAL_PROOF_HEADLINES = [
        "Join {number}+ {audience_type}",
        "Rated {score} by {number} users",
        "Trusted by {notable_companies}",
        "The #1 {category} for {audience}",
        "{Number} {audience} can't be wrong",
    ]

    URGENCY_HEADLINES = [
        "{Offer} ends {timeframe}",
        "Limited spots available",
        "Early access closing soon",
        "{Discount}% off for new users",
        "Start your free trial today",
    ]

    # Descriptions (30 chars max)
    TRUST_DESCRIPTIONS = [
        "Free trial • No credit card",
        "30-day money-back guarantee",
        "Rated 4.8★ by 10,000+ users",
        "As featured in {publication}",
        "Used by {number}+ companies",
    ]

    ACTION_DESCRIPTIONS = [
        "Start in 2 minutes",
        "See results in {timeframe}",
        "Get instant access",
        "Claim your free {resource}",
        "Try it free for {days} days",
    ]

    QUALIFIER_DESCRIPTIONS = [
        "For {specific_audience}",
        "Works with {integration}",
        "Available on iOS & Android",
        "No experience needed",
        "Cancel anytime",
    ]

    @classmethod
    def get_headlines(
        cls,
        intent: str = "benefit",
        count: int = 5
    ) -> List[str]:
        """
        Get headline templates by intent.

        Args:
            intent: Headline intent (curiosity, benefit, social_proof, urgency)
            count: Number to return

        Returns:
            List of headline templates
        """
        if intent == "curiosity":
            return cls.CURIOSITY_HEADLINES[:count]
        elif intent == "benefit":
            return cls.BENEFIT_HEADLINES[:count]
        elif intent == "social_proof":
            return cls.SOCIAL_PROOF_HEADLINES[:count]
        elif intent == "urgency":
            return cls.URGENCY_HEADLINES[:count]
        else:
            # Return mix
            return (cls.BENEFIT_HEADLINES[:2] +
                    cls.CURIOSITY_HEADLINES[:2] +
                    cls.SOCIAL_PROOF_HEADLINES[:1])[:count]

    @classmethod
    def get_descriptions(
        cls,
        type: str = "trust",
        count: int = 5
    ) -> List[str]:
        """
        Get description templates by type.

        Args:
            type: Description type (trust, action, qualifier)
            count: Number to return

        Returns:
            List of description templates
        """
        if type == "trust":
            return cls.TRUST_DESCRIPTIONS[:count]
        elif type == "action":
            return cls.ACTION_DESCRIPTIONS[:count]
        elif type == "qualifier":
            return cls.QUALIFIER_DESCRIPTIONS[:count]
        else:
            return (cls.TRUST_DESCRIPTIONS[:2] +
                    cls.ACTION_DESCRIPTIONS[:2] +
                    cls.QUALIFIER_DESCRIPTIONS[:1])[:count]


def get_headlines(intent: str = "benefit", count: int = 5) -> List[str]:
    """Convenience function to get headlines."""
    return HeadlineLibrary.get_headlines(intent, count)


def get_descriptions(type: str = "trust", count: int = 5) -> List[str]:
    """Convenience function to get descriptions."""
    return HeadlineLibrary.get_descriptions(type, count)
