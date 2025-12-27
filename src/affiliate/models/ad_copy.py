"""Ad copy data models."""

from enum import Enum
from typing import Optional, List, Dict
from pydantic import BaseModel, Field


class AdFormat(str, Enum):
    """Ad format type."""
    SINGLE_IMAGE = "single_image"
    VIDEO = "video"
    CAROUSEL = "carousel"
    STORY = "story"


class AdPlatform(str, Enum):
    """Advertising platform."""
    META = "meta"  # Facebook/Instagram
    GOOGLE = "google"
    TIKTOK = "tiktok"
    LINKEDIN = "linkedin"


class HookType(str, Enum):
    """Type of ad hook."""
    CURIOSITY = "curiosity"
    PROBLEM = "problem"
    STORY = "story"
    EDUCATIONAL = "educational"
    SOCIAL_PROOF = "social_proof"
    CONTRARIAN = "contrarian"


class ComplianceStatus(str, Enum):
    """Compliance check status."""
    APPROVED = "approved"  # ✅ Ready to run
    WARNING = "warning"  # ⚠️ Needs revision
    REJECTED = "rejected"  # 🔴 Do not run


class AdVariation(BaseModel):
    """Single ad variation."""

    # Content
    primary_text: str = Field(..., description="Primary ad text (up to 500 chars)")
    headline: str = Field(..., description="Headline (up to 40 chars)")
    description: Optional[str] = Field(None, description="Description (up to 30 chars)")
    cta_button: str = Field("Learn More", description="CTA button text")

    # Metadata
    hook_type: HookType = Field(..., description="Type of hook used")
    angle: str = Field(..., description="Marketing angle")

    # Compliance
    compliance_status: ComplianceStatus = Field(..., description="Compliance check result")
    compliance_notes: List[str] = Field(default_factory=list, description="Compliance issues/notes")

    class Config:
        """Pydantic config."""
        use_enum_values = True


class VideoScene(BaseModel):
    """Single scene in a video script."""

    timestamp: str = Field(..., description="Scene timestamp (e.g., '0:00-0:03')")
    visual: str = Field(..., description="Visual description")
    audio: str = Field(..., description="Audio/voiceover text")
    duration_seconds: int = Field(..., description="Scene duration in seconds")


class VideoScript(BaseModel):
    """Video ad script."""

    # Basic Info
    length_seconds: int = Field(..., description="Total video length")
    style: str = Field(..., description="Video style (talking-head, screen-record, etc.)")

    # Content
    scenes: List[VideoScene] = Field(..., description="Scene-by-scene breakdown")

    # Production Notes
    music_suggestion: Optional[str] = None
    pacing_notes: Optional[str] = None
    text_overlays: List[str] = Field(default_factory=list)
    thumbnail_timestamp: Optional[str] = None
    caption_requirement: bool = True

    # Compliance
    compliance_status: ComplianceStatus = Field(..., description="Compliance check result")
    compliance_notes: List[str] = Field(default_factory=list)

    class Config:
        """Pydantic config."""
        use_enum_values = True


class CarouselCard(BaseModel):
    """Single card in a carousel ad."""

    card_number: int = Field(..., description="Card position (1-based)")
    headline: str = Field(..., description="Card headline")
    description: Optional[str] = Field(None, description="Card description")
    image_concept: str = Field(..., description="Image/visual concept")
    design_notes: Optional[str] = Field(None, description="Design specifications")


class CarouselAd(BaseModel):
    """Carousel ad with multiple cards."""

    # Primary text applies to all cards
    primary_text: str = Field(..., description="Primary text for carousel")

    # Cards
    cards: List[CarouselCard] = Field(..., description="Carousel cards")

    # Design
    design_specs: Dict[str, str] = Field(
        default_factory=lambda: {
            "dimensions": "1080x1080 or 1080x1350",
            "text_coverage": "Max 20% of image",
            "visual_consistency": "Same color scheme and fonts",
        }
    )

    # Compliance
    compliance_status: ComplianceStatus
    compliance_notes: List[str] = Field(default_factory=list)

    class Config:
        """Pydantic config."""
        use_enum_values = True


class RetargetingSequence(BaseModel):
    """Retargeting ad sequence."""

    audience_segment: str = Field(..., description="Audience segment being targeted")
    time_window: str = Field(..., description="Retargeting window (e.g., '1-7 days')")
    frequency_cap: str = Field(..., description="Recommended frequency cap")

    # Ad sequence
    ads: List[AdVariation] = Field(..., description="Ads in sequence")

    # Sequencing
    sequencing_recommendation: str = Field(..., description="When to show each ad")


class AdCopy(BaseModel):
    """Complete ad copy package."""

    # Program Info
    program_name: str = Field(..., description="Affiliate program name")

    # Ad Details
    format: AdFormat = Field(..., description="Ad format")
    platform: AdPlatform = Field(AdPlatform.META, description="Platform")

    # Content (varies by format)
    variations: Optional[List[AdVariation]] = None
    video_script: Optional[VideoScript] = None
    carousel: Optional[CarouselAd] = None
    retargeting_sequence: Optional[RetargetingSequence] = None

    # Testing
    ab_test_recommendation: Optional[str] = None

    class Config:
        """Pydantic config."""
        use_enum_values = True
