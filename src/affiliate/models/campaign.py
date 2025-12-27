"""Campaign data models."""

from enum import Enum
from typing import Optional, List
from pydantic import BaseModel, Field
from .ad_copy import AdCopy
from .program import AffiliateProgram


class CampaignObjective(str, Enum):
    """Campaign objective."""
    AWARENESS = "awareness"
    CONSIDERATION = "consideration"
    CONVERSION = "conversion"


class EmailType(str, Enum):
    """Email sequence type."""
    WELCOME = "welcome"
    NURTURE = "nurture"
    ABANDONED = "abandoned"
    CONVERSION = "conversion"
    ONBOARDING = "onboarding"


class Email(BaseModel):
    """Single email in a sequence."""

    email_number: int = Field(..., description="Email position in sequence")
    name: str = Field(..., description="Email name/purpose")
    send_timing: str = Field(..., description="When to send (e.g., 'Immediately', '+2 days')")

    # Content
    subject_line_a: str = Field(..., description="Subject line option A")
    subject_line_b: str = Field(..., description="Subject line option B")
    preview_text: str = Field(..., description="Preview text (50-90 chars)")
    body: str = Field(..., description="Email body copy")

    # CTA
    cta_text: str = Field(..., description="CTA button text")
    cta_link: str = Field(..., description="CTA destination")


class EmailSequence(BaseModel):
    """Email sequence."""

    sequence_type: EmailType = Field(..., description="Type of email sequence")
    length: int = Field(..., description="Number of emails")

    # Emails
    emails: List[Email] = Field(..., description="Emails in sequence")

    # Logic
    trigger: str = Field(..., description="What starts this sequence")
    exit_conditions: List[str] = Field(default_factory=list, description="When to remove from sequence")
    branch_points: Optional[str] = Field(None, description="Conditional logic for personalization")

    class Config:
        """Pydantic config."""
        use_enum_values = True


class LandingPageSection(BaseModel):
    """Section of a landing page."""

    section_name: str = Field(..., description="Section name")
    headline: Optional[str] = None
    subheadline: Optional[str] = None
    body: Optional[str] = None
    cta: Optional[str] = None
    elements: List[str] = Field(default_factory=list, description="Additional elements")


class LandingPage(BaseModel):
    """Landing page copy."""

    # Basic Info
    angle: str = Field(..., description="Marketing angle")

    # Sections
    hero: LandingPageSection
    problem_solution: Optional[LandingPageSection] = None
    features_benefits: LandingPageSection
    social_proof: Optional[LandingPageSection] = None
    faq: Optional[LandingPageSection] = None
    final_cta: LandingPageSection

    # Design Notes
    trust_badges: List[str] = Field(default_factory=list)
    required_disclaimers: List[str] = Field(default_factory=list)


class ABTest(BaseModel):
    """A/B test plan."""

    element: str = Field(..., description="Element being tested")
    hypothesis: str = Field(..., description="Test hypothesis")

    # Variations
    control: str = Field(..., description="Control (A)")
    variation: str = Field(..., description="Variation (B)")

    # Metrics
    primary_metric: str = Field(..., description="Primary success metric")
    secondary_metrics: List[str] = Field(default_factory=list)

    # Test Parameters
    sample_size_needed: Optional[int] = None
    test_duration_days: Optional[int] = None
    significance_level: float = 0.95

    # Next Steps
    if_a_wins: str = Field(..., description="What to do if control wins")
    if_b_wins: str = Field(..., description="What to do if variation wins")


class Campaign(BaseModel):
    """Complete marketing campaign."""

    # Program
    program: AffiliateProgram = Field(..., description="Affiliate program")

    # Budget & Duration
    budget: float = Field(..., description="Total budget")
    duration_days: int = Field(..., description="Campaign duration in days")
    objective: CampaignObjective = Field(..., description="Campaign objective")

    # Creative Assets
    ad_copy: List[AdCopy] = Field(default_factory=list, description="Ad variations")
    landing_page: Optional[LandingPage] = None
    email_sequence: Optional[EmailSequence] = None

    # Testing
    ab_tests: List[ABTest] = Field(default_factory=list)

    # Projections
    roi_projection: Optional[dict] = None

    class Config:
        """Pydantic config."""
        use_enum_values = True
