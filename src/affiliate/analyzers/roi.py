"""ROI calculation and projection engine."""

from typing import Dict
from ..models import (
    AffiliateProgram,
    ROIProjection,
    ROICalculation,
    PerformanceMetrics,
    TrafficSource,
    ProgramVertical
)


# Benchmark CTR by vertical and traffic source
BENCHMARK_CTR = {
    (ProgramVertical.SAAS, TrafficSource.META): {"conservative": 0.010, "moderate": 0.015, "optimistic": 0.020},
    (ProgramVertical.FINANCE, TrafficSource.META): {"conservative": 0.005, "moderate": 0.010, "optimistic": 0.015},
    (ProgramVertical.CRYPTO, TrafficSource.META): {"conservative": 0.008, "moderate": 0.012, "optimistic": 0.015},
}

# Benchmark CPM by vertical and traffic source
BENCHMARK_CPM = {
    (ProgramVertical.SAAS, TrafficSource.META): {"conservative": 12.0, "moderate": 10.0, "optimistic": 8.0},
    (ProgramVertical.FINANCE, TrafficSource.META): {"conservative": 18.0, "moderate": 15.0, "optimistic": 12.0},
    (ProgramVertical.CRYPTO, TrafficSource.META): {"conservative": 20.0, "moderate": 16.0, "optimistic": 13.0},
}

# Benchmark landing page conversion rates
BENCHMARK_CVR = {
    "conservative": 0.01,  # 1%
    "moderate": 0.025,     # 2.5%
    "optimistic": 0.05,    # 5%
}


def calculate_roi_projection(
    program: AffiliateProgram,
    budget: float,
    traffic_source: TrafficSource = TrafficSource.META,
    custom_metrics: Dict[str, PerformanceMetrics] = None
) -> ROIProjection:
    """
    Calculate multi-scenario ROI projection for an affiliate program.

    Args:
        program: Affiliate program to analyze
        budget: Total ad budget
        traffic_source: Traffic source (default: Meta)
        custom_metrics: Optional custom metrics override

    Returns:
        ROIProjection with conservative, moderate, and optimistic scenarios
    """
    # Get benchmark metrics or use custom
    if custom_metrics:
        metrics_conservative = custom_metrics.get("conservative")
        metrics_moderate = custom_metrics.get("moderate")
        metrics_optimistic = custom_metrics.get("optimistic")
    else:
        metrics_conservative = _get_benchmark_metrics(program, traffic_source, "conservative")
        metrics_moderate = _get_benchmark_metrics(program, traffic_source, "moderate")
        metrics_optimistic = _get_benchmark_metrics(program, traffic_source, "optimistic")

    # Calculate each scenario
    conservative = _calculate_scenario(budget, metrics_conservative)
    moderate = _calculate_scenario(budget, metrics_moderate)
    optimistic = _calculate_scenario(budget, metrics_optimistic)

    # Generate sensitivity analysis
    sensitivity = _generate_sensitivity_analysis(budget, metrics_moderate)

    # Generate recommendation
    recommendation = _generate_roi_recommendation(program, moderate, conservative, optimistic)

    return ROIProjection(
        program_name=program.name,
        traffic_source=traffic_source,
        budget=budget,
        conservative=conservative,
        moderate=moderate,
        optimistic=optimistic,
        sensitivity=sensitivity,
        recommendation=recommendation
    )


def _get_benchmark_metrics(
    program: AffiliateProgram,
    traffic_source: TrafficSource,
    scenario: str
) -> PerformanceMetrics:
    """Get benchmark metrics for a scenario."""
    # Get CTR
    ctr_key = (program.vertical, traffic_source)
    ctr = BENCHMARK_CTR.get(ctr_key, BENCHMARK_CTR[(ProgramVertical.SAAS, TrafficSource.META)])[scenario]

    # Get CPM
    cpm = BENCHMARK_CPM.get(ctr_key, BENCHMARK_CPM[(ProgramVertical.SAAS, TrafficSource.META)])[scenario]

    # Get CVR
    cvr = BENCHMARK_CVR[scenario]

    # Estimate commission per conversion
    commission_per_conversion = _estimate_commission(program)

    metrics = PerformanceMetrics(
        cpm=cpm,
        ctr=ctr,
        landing_page_cvr=cvr,
        commission_per_conversion=commission_per_conversion
    )
    metrics.calculate_derived_metrics()

    return metrics


def _estimate_commission(program: AffiliateProgram) -> float:
    """Estimate average commission per conversion."""
    # Use average_order_value if available
    if program.average_order_value:
        return program.average_order_value

    # Otherwise use EPC as proxy (though not perfect)
    if program.epc:
        # Rough estimate: EPC * 100 clicks (very rough)
        return program.epc * 50

    # Fallback defaults by type
    from ..models import CommissionType
    defaults = {
        CommissionType.CPA: 100.0,
        CommissionType.REVENUE_SHARE: 50.0,
        CommissionType.RECURRING: 75.0,
        CommissionType.HYBRID: 150.0,
    }

    return defaults.get(program.commission_type, 100.0)


def _calculate_scenario(budget: float, metrics: PerformanceMetrics) -> ROICalculation:
    """Calculate ROI for a single scenario."""
    # Calculate reach
    impressions = int((budget / metrics.cpm) * 1000)
    clicks = int(impressions * metrics.ctr)
    conversions = int(clicks * metrics.landing_page_cvr)

    # Calculate financials
    gross_revenue = conversions * metrics.commission_per_conversion
    net_profit = gross_revenue - budget
    roi_percentage = (net_profit / budget * 100) if budget > 0 else 0

    # Calculate break-even CVR
    # breakeven_revenue = budget
    # conversions_needed = budget / metrics.commission_per_conversion
    # clicks_from_budget = (budget / metrics.cpm) * 1000 * metrics.ctr
    breakeven_cvr = (budget / metrics.commission_per_conversion) / clicks if clicks > 0 else 0

    return ROICalculation(
        ad_budget=budget,
        metrics=metrics,
        impressions=impressions,
        clicks=clicks,
        conversions=conversions,
        gross_revenue=gross_revenue,
        net_profit=net_profit,
        roi_percentage=roi_percentage,
        breakeven_cvr=breakeven_cvr
    )


def _generate_sensitivity_analysis(budget: float, base_metrics: PerformanceMetrics) -> Dict[str, str]:
    """Generate what-if sensitivity scenarios."""
    sensitivity = {}

    # Test CTR increase
    modified_metrics = PerformanceMetrics(**base_metrics.dict())
    modified_metrics.ctr += 0.005  # +0.5% CTR
    modified_metrics.calculate_derived_metrics()
    result = _calculate_scenario(budget, modified_metrics)
    sensitivity["ctr_up_0.5%"] = f"If CTR ↑ 0.5%: ROI → {result.roi_percentage:.1f}%"

    # Test CVR increase
    modified_metrics = PerformanceMetrics(**base_metrics.dict())
    modified_metrics.landing_page_cvr += 0.01  # +1% CVR
    modified_metrics.calculate_derived_metrics()
    result = _calculate_scenario(budget, modified_metrics)
    sensitivity["cvr_up_1%"] = f"If CVR ↑ 1%: ROI → {result.roi_percentage:.1f}%"

    # Test CPM decrease
    modified_metrics = PerformanceMetrics(**base_metrics.dict())
    modified_metrics.cpm -= 5.0  # -$5 CPM
    modified_metrics.calculate_derived_metrics()
    result = _calculate_scenario(budget, modified_metrics)
    sensitivity["cpm_down_$5"] = f"If CPM ↓ $5: ROI → {result.roi_percentage:.1f}%"

    return sensitivity


def _generate_roi_recommendation(
    program: AffiliateProgram,
    moderate: ROICalculation,
    conservative: ROICalculation,
    optimistic: ROICalculation
) -> str:
    """Generate recommendation based on ROI calculations."""
    if moderate.roi_percentage >= 100:
        return (
            f"STRONG RECOMMENDATION: {program.name} shows excellent ROI potential "
            f"({moderate.roi_percentage:.0f}% in moderate scenario). "
            f"Even conservative scenario projects {conservative.roi_percentage:.0f}% ROI."
        )
    elif moderate.roi_percentage >= 50:
        return (
            f"RECOMMENDED: {program.name} shows good ROI potential "
            f"({moderate.roi_percentage:.0f}% in moderate scenario). "
            f"Focus on optimizing landing page CVR to improve results."
        )
    elif moderate.roi_percentage >= 0:
        return (
            f"PROCEED WITH CAUTION: {program.name} shows marginal profitability "
            f"({moderate.roi_percentage:.0f}% ROI). Success depends on achieving "
            f"above-average conversion rates (target {moderate.breakeven_cvr*100:.2f}%+ CVR)."
        )
    else:
        return (
            f"NOT RECOMMENDED at current budget: {program.name} projects negative ROI "
            f"({moderate.roi_percentage:.0f}%). Would need {moderate.breakeven_cvr*100:.2f}% CVR "
            f"to break even. Consider higher-converting programs or increase budget for better CPM."
        )
