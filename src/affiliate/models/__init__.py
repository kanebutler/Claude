"""Data models for affiliate marketing tool."""

from .program import AffiliateProgram, CommissionType, ProgramVertical, ComplianceLevel, ProgramSearchFilters, ProgramComparison
from .campaign import Campaign, CampaignObjective, LandingPage, LandingPageSection, Email, EmailSequence, EmailType, ABTest
from .ad_copy import AdCopy, AdFormat, AdVariation, ComplianceStatus, HookType, AdPlatform, VideoScript, VideoScene, CarouselAd, CarouselCard, RetargetingSequence
from .analytics import ROIProjection, ROIScenario, PerformanceMetrics, TrafficSource, ROICalculation, CompetitionLevel, CompetitionAnalysis

__all__ = [
    "AffiliateProgram",
    "CommissionType",
    "ProgramVertical",
    "ComplianceLevel",
    "ProgramSearchFilters",
    "ProgramComparison",
    "Campaign",
    "CampaignObjective",
    "LandingPage",
    "LandingPageSection",
    "Email",
    "EmailSequence",
    "EmailType",
    "ABTest",
    "AdCopy",
    "AdFormat",
    "AdVariation",
    "ComplianceStatus",
    "HookType",
    "AdPlatform",
    "VideoScript",
    "VideoScene",
    "CarouselAd",
    "CarouselCard",
    "RetargetingSequence",
    "ROIProjection",
    "ROIScenario",
    "PerformanceMetrics",
    "TrafficSource",
    "ROICalculation",
    "CompetitionLevel",
    "CompetitionAnalysis",
]
