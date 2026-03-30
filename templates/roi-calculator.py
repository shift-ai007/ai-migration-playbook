"""
AI Migration ROI Calculator

Estimates the return on investment for migrating a legacy process to AI.
Adjust the input parameters to match your situation.
"""


def calculate_roi(
    # Current costs (annual)
    current_labor_hours_per_week: float = 40,
    hourly_labor_cost: float = 75,
    current_error_rate_pct: float = 5.0,
    cost_per_error: float = 500,
    current_processing_volume_per_month: int = 10000,
    
    # Migration costs (one-time)
    development_months: int = 6,
    dev_team_size: int = 3,
    avg_developer_monthly_cost: float = 15000,
    infrastructure_setup_cost: float = 20000,
    data_preparation_cost: float = 30000,
    training_and_change_mgmt_cost: float = 15000,
    
    # AI system costs (annual)
    ai_infrastructure_monthly: float = 2000,
    ai_api_cost_per_1000_requests: float = 5.0,
    ai_maintenance_hours_per_week: float = 10,
    ai_error_rate_pct: float = 1.0,
    
    # Efficiency gains
    processing_speed_multiplier: float = 5.0,
    labor_reduction_pct: float = 60,
) -> dict:
    """Calculate migration ROI over a 3-year period."""
    
    # Current annual costs
    annual_labor = current_labor_hours_per_week * 52 * hourly_labor_cost
    annual_errors = (current_error_rate_pct / 100) * current_processing_volume_per_month * 12 * cost_per_error
    current_annual_cost = annual_labor + annual_errors
    
    # One-time migration cost
    migration_cost = (
        development_months * dev_team_size * avg_developer_monthly_cost
        + infrastructure_setup_cost
        + data_preparation_cost
        + training_and_change_mgmt_cost
    )
    
    # AI annual operating cost
    ai_annual_infra = ai_infrastructure_monthly * 12
    ai_annual_api = (ai_api_cost_per_1000_requests / 1000) * current_processing_volume_per_month * 12
    ai_annual_labor = ai_maintenance_hours_per_week * 52 * hourly_labor_cost
    reduced_labor = annual_labor * (1 - labor_reduction_pct / 100)
    ai_annual_errors = (ai_error_rate_pct / 100) * current_processing_volume_per_month * 12 * cost_per_error
    ai_annual_cost = ai_annual_infra + ai_annual_api + ai_annual_labor + reduced_labor + ai_annual_errors
    
    # Savings
    annual_savings = current_annual_cost - ai_annual_cost
    
    # 3-year analysis
    year1_net = -migration_cost + annual_savings
    year2_net = annual_savings
    year3_net = annual_savings
    total_3yr_net = year1_net + year2_net + year3_net
    roi_3yr_pct = (total_3yr_net / migration_cost) * 100
    
    # Payback period (months)
    if annual_savings > 0:
        payback_months = migration_cost / (annual_savings / 12)
    else:
        payback_months = float("inf")
    
    return {
        "current_annual_cost": round(current_annual_cost),
        "migration_cost": round(migration_cost),
        "ai_annual_cost": round(ai_annual_cost),
        "annual_savings": round(annual_savings),
        "year_1_net": round(year1_net),
        "year_2_net": round(year2_net),
        "year_3_net": round(year3_net),
        "total_3yr_net": round(total_3yr_net),
        "roi_3yr_pct": round(roi_3yr_pct, 1),
        "payback_months": round(payback_months, 1),
    }


if __name__ == "__main__":
    result = calculate_roi()
    
    print("=" * 50)
    print("  AI Migration ROI Analysis")
    print("=" * 50)
    print(f"  Current annual cost:   ${result['current_annual_cost']:>12,}")
    print(f"  Migration cost:        ${result['migration_cost']:>12,}")
    print(f"  AI annual cost:        ${result['ai_annual_cost']:>12,}")
    print(f"  Annual savings:        ${result['annual_savings']:>12,}")
    print("-" * 50)
    print(f"  Year 1 net:            ${result['year_1_net']:>12,}")
    print(f"  Year 2 net:            ${result['year_2_net']:>12,}")
    print(f"  Year 3 net:            ${result['year_3_net']:>12,}")
    print(f"  3-year total:          ${result['total_3yr_net']:>12,}")
    print(f"  3-year ROI:            {result['roi_3yr_pct']:>11.1f}%")
    print(f"  Payback period:        {result['payback_months']:>9.1f} months")
    print("=" * 50)
