"""Analytics and ROI data models."""

from enum import Enum
from typing import Optional, Dict, List
from pydantic import BaseModel, Field


class TrafficSource(str, Enum):
    """Traffic source."""
    META = "meta"
    GOOGLE = "google"
    TIKTOK = "tiktok"
    LINKEDIN = "linkedin"
    ORGANIC = "organic"


class ROIScenario(str, Enum):
    """ROI projection scenario."""
    CONSERVATIVE = "conservative"
    MODERATE = "moderate"
    OPTIMISTIC = "optimistic"


class PerformanceMetrics(BaseModel):
    """Performance metrics for calculations."""

    # Input Metrics
    cpm: float = Field(..., description="Cost per 1000 impressions")
    ctr: float = Field(..., description="Click-through rate (as decimal, e.g., 0.015)")
    landing_page_cvr: float = Field(..., description="Landing page conversion rate (as decimal)")
    commission_per_conversion: float = Field(..., description="Average commission per conversion")

    # Calculated Metrics
    cpc: Optional[float] = Field(None, description="Cost per click")
    cpa: Optional[float] = Field(None, description="Cost per acquisition")

    def calculate_derived_metrics(self):
        """Calculate CPC and CPA from base metrics."""
        if self.ctr > 0:
            self.cpc = self.cpm / (self.ctr * 1000)

        if self.ctr > 0 and self.landing_page_cvr > 0:
            clicks_per_1000_impressions = self.ctr * 1000
            conversions_per_1000_impressions = clicks_per_1000_impressions * self.landing_page_cvr
            if conversions_per_1000_impressions > 0:
                self.cpa = self.cpm / conversions_per_1000_impressions

    class Config:
        """Pydantic config."""
        use_enum_values = True


class ROICalculation(BaseModel):
    """Single ROI calculation."""

    # Inputs
    ad_budget: float = Field(..., description="Ad spend budget")
    metrics: PerformanceMetrics = Field(..., description="Performance metrics")

    # Calculated Results
    impressions: int = Field(..., description="Estimated impressions")
    clicks: int = Field(..., description="Estimated clicks")
    conversions: int = Field(..., description="Estimated conversions")

    # Financial
    gross_revenue: float = Field(..., description="Gross commission revenue")
    net_profit: float = Field(..., description="Net profit (revenue - costs)")
    roi_percentage: float = Field(..., description="ROI as percentage")

    # Break-even
    breakeven_cvr: float = Field(..., description="CVR needed to break even")


class ROIProjection(BaseModel):
    """Multi-scenario ROI projection."""

    # Program Info
    program_name: str = Field(..., description="Affiliate program")
    traffic_source: TrafficSource = Field(..., description="Traffic source")

    # Budget
    budget: float = Field(..., description="Total budget")

    # Scenarios
    conservative: ROICalculation = Field(..., description="Conservative scenario")
    moderate: ROICalculation = Field(..., description="Moderate scenario")
    optimistic: ROICalculation = Field(..., description="Optimistic scenario")

    # Sensitivity Analysis
    sensitivity: Dict[str, str] = Field(
        default_factory=dict,
        description="What-if scenarios (e.g., 'If CTR ↑ 0.5%: ROI → X%')"
    )

    # Recommendations
    recommendation: str = Field(..., description="Overall recommendation")

    class Config:
        """Pydantic config."""
        use_enum_values = True


class CompetitionLevel(str, Enum):
    """Competition level."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class CompetitionAnalysis(BaseModel):
    """Competition analysis for a program/niche."""

    program_name: str = Field(..., description="Program being analyzed")
    region: str = Field(..., description="Geographic region")

    # Analysis
    competition_level: CompetitionLevel = Field(..., description="Overall competition level")
    estimated_cpm: str = Field(..., description="Estimated CPM range")

    # Insights
    saturated_angles: List[str] = Field(default_factory=list, description="Oversaturated angles to avoid")
    opportunity_angles: List[str] = Field(default_factory=list, description="Underutilized angles")

    # Recommendations
    recommended_strategy: str = Field(..., description="Recommended approach")
    estimated_budget_needed: Optional[str] = Field(None, description="Minimum recommended budget")

    class Config:
        """Pydantic config."""
        use_enum_values = True
