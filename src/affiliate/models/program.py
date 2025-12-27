"""Affiliate program data models."""

from enum import Enum
from typing import Optional, List
from pydantic import BaseModel, Field, HttpUrl


class ProgramVertical(str, Enum):
    """Program vertical/category."""
    SAAS = "saas"
    FINANCE = "finance"
    CRYPTO = "crypto"


class CommissionType(str, Enum):
    """Commission structure type."""
    CPA = "cpa"  # Cost per acquisition (one-time)
    REVENUE_SHARE = "revenue_share"  # Percentage of sales
    RECURRING = "recurring"  # Recurring commission
    HYBRID = "hybrid"  # Combination


class ComplianceLevel(str, Enum):
    """Ad platform compliance difficulty."""
    GREEN = "green"  # Easy to advertise
    YELLOW = "yellow"  # Some restrictions
    RED = "red"  # Highly restricted


class AffiliateProgram(BaseModel):
    """Affiliate program model."""

    # Basic Info
    name: str = Field(..., description="Program name")
    company: str = Field(..., description="Company name")
    vertical: ProgramVertical = Field(..., description="Program vertical")
    description: Optional[str] = Field(None, description="Program description")

    # Commission Structure
    commission_type: CommissionType = Field(..., description="Commission type")
    commission_rate: str = Field(..., description="Commission rate (e.g., '30%', '$200')")
    commission_details: Optional[str] = Field(None, description="Additional commission details")

    # Terms
    cookie_duration: int = Field(..., description="Cookie duration in days")
    payout_threshold: Optional[float] = Field(None, description="Minimum payout threshold")
    payout_frequency: str = Field("monthly", description="Payout frequency")

    # Performance Metrics
    epc: Optional[float] = Field(None, description="Earnings per click (estimated)")
    conversion_rate: Optional[float] = Field(None, description="Estimated conversion rate")
    average_order_value: Optional[float] = Field(None, description="Average order value")

    # Platform Compliance
    meta_compliance: ComplianceLevel = Field(..., description="Meta ads compliance level")
    meta_restrictions: List[str] = Field(default_factory=list, description="Specific Meta restrictions")

    # Application
    application_url: Optional[HttpUrl] = Field(None, description="Application URL")
    application_requirements: List[str] = Field(default_factory=list, description="Application requirements")
    approval_time: Optional[str] = Field(None, description="Typical approval time")

    # Additional Info
    network: Optional[str] = Field(None, description="Affiliate network (if applicable)")
    regions: List[str] = Field(default_factory=list, description="Supported regions")

    # Recommended Angles
    recommended_angles: List[str] = Field(default_factory=list, description="Recommended marketing angles")

    class Config:
        """Pydantic config."""
        use_enum_values = True


class ProgramSearchFilters(BaseModel):
    """Filters for searching programs."""

    vertical: Optional[ProgramVertical] = None
    min_commission_rate: Optional[float] = None
    min_cookie_duration: Optional[int] = None
    min_epc: Optional[float] = None
    commission_type: Optional[CommissionType] = None
    meta_compliance: Optional[List[ComplianceLevel]] = None
    regions: Optional[List[str]] = None

    class Config:
        """Pydantic config."""
        use_enum_values = True


class ProgramComparison(BaseModel):
    """Side-by-side program comparison."""

    program1: AffiliateProgram
    program2: AffiliateProgram

    # Comparison metrics
    commission_winner: str  # Which has better commission
    cookie_winner: str  # Which has better cookie duration
    compliance_winner: str  # Which is easier to advertise
    epc_winner: Optional[str] = None

    # Recommendations
    recommendation: str
    reasoning: str
