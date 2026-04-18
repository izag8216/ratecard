"""Basic ratecard usage example."""

from ratecard.calculator import calc_rate, judge_project, compare_models, breakdown_year

# Calculate your optimal hourly rate
rate = calc_rate(
    target_income=8_000_000,
    annual_expenses=1_200_000,
    tax_rate=0.30,
    billable_weeks=46,
    hours_per_week=30,
)
print(f"Your hourly rate: ${rate.hourly_rate:,.2f}")
print(f"Daily rate: ${rate.daily_rate:,.2f}")
print(f"Annual net: ${rate.annual_net:,.2f}")

# Judge a fixed-bid project
project = judge_project(
    fixed_price=500_000,
    estimated_hours=120,
    your_rate=rate.hourly_rate,
)
print(f"\nEffective rate: ${project.effective_hourly_rate:,.2f}/h")
print(f"Margin: {project.margin_percent:+.1f}%")
print(f"Recommendation: {project.recommendation}")

# Compare hourly vs retainer
comparison = compare_models(
    hourly_rate=rate.hourly_rate,
    monthly_hours=50,
    retainer_amount=200_000,
)
print(f"\nHourly monthly: ${comparison.hourly_monthly_gross:,.2f}")
print(f"Retainer monthly: ${comparison.retainer_monthly:,.2f}")
print(f"Break-even: {comparison.break_even_hours:.1f}h")
