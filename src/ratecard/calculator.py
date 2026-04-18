"""Core rate calculation engine."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RateResult:
    hourly_rate: float
    daily_rate: float
    monthly_rate: float
    annual_gross: float
    annual_net: float
    annual_expenses: float
    annual_taxes: float
    billable_hours_per_week: float
    billable_weeks: int


@dataclass(frozen=True)
class JudgeResult:
    fixed_price: float
    estimated_hours: float
    effective_hourly_rate: float
    your_hourly_rate: float
    difference: float
    margin_percent: float
    recommendation: str


@dataclass(frozen=True)
class CompareResult:
    hourly_rate: float
    monthly_hours: float
    hourly_monthly_gross: float
    retainer_monthly: float
    retainer_effective_rate: float
    break_even_hours: float
    recommendation: str


@dataclass(frozen=True)
class MonthlyBreakdown:
    month: int
    gross_income: float
    taxes: float
    expenses: float
    net_income: float
    cumulative_net: float


@dataclass(frozen=True)
class BreakdownResult:
    annual_gross: float
    annual_taxes: float
    annual_expenses: float
    annual_net: float
    monthly_average_net: float
    months: list[MonthlyBreakdown]


def calc_rate(
    target_income: float,
    annual_expenses: float,
    billable_weeks: int = 46,
    hours_per_week: float = 30,
    tax_rate: float = 0.0,
    buffer_percent: float = 10.0,
) -> RateResult:
    """Reverse-calculate hourly rate from target income.

    Args:
        target_income: Desired annual net income
        annual_expenses: Annual business expenses
        billable_weeks: Weeks available for billable work
        hours_per_week: Billable hours per week
        tax_rate: Income tax rate as decimal (e.g. 0.30)
        buffer_percent: Safety buffer percentage
    """
    buffer_factor = 1 + (buffer_percent / 100)

    gross_needed = (target_income + annual_expenses) * buffer_factor
    if tax_rate > 0:
        gross_needed = gross_needed / (1 - tax_rate)

    total_billable_hours = billable_weeks * hours_per_week
    if total_billable_hours <= 0:
        raise ValueError("Total billable hours must be positive")

    hourly_rate = round(gross_needed / total_billable_hours, 2)
    daily_rate = round(hourly_rate * 8, 2)
    monthly_rate = round(hourly_rate * hours_per_week * 4, 2)

    annual_taxes = gross_needed * tax_rate if tax_rate > 0 else 0

    return RateResult(
        hourly_rate=hourly_rate,
        daily_rate=daily_rate,
        monthly_rate=monthly_rate,
        annual_gross=round(gross_needed, 2),
        annual_net=round(gross_needed - annual_taxes - annual_expenses, 2),
        annual_expenses=round(annual_expenses, 2),
        annual_taxes=round(annual_taxes, 2),
        billable_hours_per_week=hours_per_week,
        billable_weeks=billable_weeks,
    )


def judge_project(
    fixed_price: float,
    estimated_hours: float,
    your_rate: float,
    expenses: float = 0.0,
) -> JudgeResult:
    """Evaluate whether a fixed-bid project is worth taking.

    Args:
        fixed_price: Project's fixed bid amount
        estimated_hours: Your estimated hours to complete
        your_rate: Your standard hourly rate
        expenses: Any project-specific expenses
    """
    if estimated_hours <= 0:
        raise ValueError("Estimated hours must be positive")

    effective_rate = (fixed_price - expenses) / estimated_hours
    difference = effective_rate - your_rate
    margin = (difference / your_rate) * 100 if your_rate > 0 else 0

    if margin >= 20:
        recommendation = "TAKE IT - Excellent margin (20%+ above your rate)"
    elif margin >= 0:
        recommendation = "ACCEPTABLE - At or above your rate"
    elif margin >= -20:
        recommendation = "CAUTION - Below your rate, consider negotiating"
    else:
        recommendation = "PASS - Significantly below your rate (-20% or more)"

    return JudgeResult(
        fixed_price=round(fixed_price, 2),
        estimated_hours=round(estimated_hours, 2),
        effective_hourly_rate=round(effective_rate, 2),
        your_hourly_rate=round(your_rate, 2),
        difference=round(difference, 2),
        margin_percent=round(margin, 2),
        recommendation=recommendation,
    )


def compare_models(
    hourly_rate: float,
    monthly_hours: float,
    retainer_amount: float,
) -> CompareResult:
    """Compare hourly billing vs retainer model.

    Args:
        hourly_rate: Your hourly rate
        monthly_hours: Expected monthly hours
        retainer_amount: Monthly retainer fee
    """
    hourly_monthly = hourly_rate * monthly_hours
    retainer_effective = retainer_amount / monthly_hours if monthly_hours > 0 else 0
    break_even = retainer_amount / hourly_rate if hourly_rate > 0 else 0

    diff = retainer_amount - hourly_monthly
    if diff >= 0:
        recommendation = "RETAINER WINS - Higher or equal to hourly billing"
    elif hourly_monthly > 0 and abs(diff) / hourly_monthly <= 0.10:
        recommendation = "COMPARABLE - Within 10% of hourly, consider stability benefit"
    else:
        recommendation = "HOURLY WINS - Retainer is significantly lower"

    return CompareResult(
        hourly_rate=round(hourly_rate, 2),
        monthly_hours=round(monthly_hours, 2),
        hourly_monthly_gross=round(hourly_monthly, 2),
        retainer_monthly=round(retainer_amount, 2),
        retainer_effective_rate=round(retainer_effective, 2),
        break_even_hours=round(break_even, 2),
        recommendation=recommendation,
    )


def breakdown_year(
    hourly_rate: float,
    hours_per_week: float,
    billable_weeks: int,
    annual_expenses: float,
    tax_rate: float = 0.0,
    months_off: list[int] | None = None,
) -> BreakdownResult:
    """Simulate full year income breakdown month by month.

    Args:
        hourly_rate: Your hourly rate
        hours_per_week: Billable hours per week
        billable_weeks: Total billable weeks in the year
        annual_expenses: Annual business expenses
        tax_rate: Income tax rate
        months_off: List of month numbers (1-12) where no work is done
    """
    if months_off is None:
        months_off = []

    monthly_expenses = annual_expenses / 12
    weekly_income = hourly_rate * hours_per_week
    weeks_per_month = billable_weeks / 12

    months: list[MonthlyBreakdown] = []
    cumulative_net = 0.0

    for m in range(1, 13):
        gross = 0.0 if m in months_off else weekly_income * weeks_per_month
        taxes = gross * tax_rate
        net = gross - taxes - monthly_expenses
        cumulative_net += net

        months.append(MonthlyBreakdown(
            month=m,
            gross_income=round(gross, 2),
            taxes=round(taxes, 2),
            expenses=round(monthly_expenses, 2),
            net_income=round(net, 2),
            cumulative_net=round(cumulative_net, 2),
        ))

    annual_gross = sum(m.gross_income for m in months)
    annual_taxes = sum(m.taxes for m in months)

    return BreakdownResult(
        annual_gross=round(annual_gross, 2),
        annual_taxes=round(annual_taxes, 2),
        annual_expenses=round(annual_expenses, 2),
        annual_net=round(annual_gross - annual_taxes - annual_expenses, 2),
        monthly_average_net=round(
            (annual_gross - annual_taxes - annual_expenses) / 12, 2
        ),
        months=months,
    )
