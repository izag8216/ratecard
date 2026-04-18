"""Tests for core calculator module."""

import pytest

from ratecard.calculator import (
    breakdown_year,
    calc_rate,
    compare_models,
    judge_project,
)


class TestCalcRate:

    def test_basic_rate_calculation(self):
        result = calc_rate(target_income=5_000_000, annual_expenses=1_000_000)
        assert result.hourly_rate > 0
        assert result.annual_gross > 5_000_000
        assert result.billable_weeks == 46
        assert result.billable_hours_per_week == 30

    def test_with_tax(self):
        result = calc_rate(
            target_income=5_000_000,
            annual_expenses=1_000_000,
            tax_rate=0.30,
        )
        assert result.annual_taxes > 0
        assert result.annual_net < result.annual_gross

    def test_with_buffer(self):
        no_buffer = calc_rate(target_income=5_000_000, annual_expenses=0, buffer_percent=0)
        with_buffer = calc_rate(target_income=5_000_000, annual_expenses=0, buffer_percent=20)
        assert with_buffer.hourly_rate > no_buffer.hourly_rate

    def test_custom_weeks_and_hours(self):
        result = calc_rate(
            target_income=8_000_000,
            annual_expenses=1_200_000,
            billable_weeks=40,
            hours_per_week=25,
        )
        assert result.billable_weeks == 40
        assert result.billable_hours_per_week == 25
        assert result.hourly_rate > 0

    def test_zero_expenses(self):
        result = calc_rate(target_income=3_000_000, annual_expenses=0)
        assert result.annual_expenses == 0
        assert result.hourly_rate > 0

    def test_zero_billable_hours_raises(self):
        with pytest.raises(ValueError, match="positive"):
            calc_rate(target_income=1_000_000, annual_expenses=0, hours_per_week=0)

    def test_zero_billable_weeks_raises(self):
        with pytest.raises(ValueError, match="positive"):
            calc_rate(target_income=1_000_000, annual_expenses=0, billable_weeks=0)

    def test_daily_rate_is_8x_hourly(self):
        result = calc_rate(target_income=5_000_000, annual_expenses=0)
        assert abs(result.daily_rate - result.hourly_rate * 8) < 0.01

    def test_returns_frozen_dataclass(self):
        result = calc_rate(target_income=1_000_000, annual_expenses=0)
        with pytest.raises(AttributeError):
            result.hourly_rate = 0


class TestJudgeProject:

    def test_profitable_project(self):
        result = judge_project(fixed_price=500_000, estimated_hours=80, your_rate=5000)
        assert result.effective_hourly_rate > result.your_hourly_rate
        assert result.margin_percent > 0
        assert "TAKE IT" in result.recommendation

    def test_below_rate_project(self):
        result = judge_project(fixed_price=200_000, estimated_hours=80, your_rate=5000)
        assert result.effective_hourly_rate < result.your_hourly_rate
        assert result.margin_percent < 0

    def test_at_rate_project(self):
        result = judge_project(fixed_price=400_000, estimated_hours=80, your_rate=5000)
        assert abs(result.effective_hourly_rate - result.your_hourly_rate) < 0.01
        assert "ACCEPTABLE" in result.recommendation

    def test_with_expenses(self):
        result = judge_project(fixed_price=500_000, estimated_hours=80, your_rate=5000, expenses=50_000)
        result_no_exp = judge_project(fixed_price=500_000, estimated_hours=80, your_rate=5000)
        assert result.effective_hourly_rate < result_no_exp.effective_hourly_rate

    def test_zero_hours_raises(self):
        with pytest.raises(ValueError, match="positive"):
            judge_project(fixed_price=100_000, estimated_hours=0, your_rate=5000)

    def test_negative_hours_raises(self):
        with pytest.raises(ValueError, match="positive"):
            judge_project(fixed_price=100_000, estimated_hours=-10, your_rate=5000)

    def test_returns_frozen_dataclass(self):
        result = judge_project(fixed_price=500_000, estimated_hours=80, your_rate=5000)
        with pytest.raises(AttributeError):
            result.fixed_price = 0


class TestCompareModels:

    def test_hourly_wins(self):
        result = compare_models(hourly_rate=5000, monthly_hours=80, retainer_amount=300_000)
        assert result.hourly_monthly_gross > result.retainer_monthly
        assert "HOURLY" in result.recommendation

    def test_retainer_wins(self):
        result = compare_models(hourly_rate=5000, monthly_hours=80, retainer_amount=500_000)
        assert result.retainer_monthly > result.hourly_monthly_gross
        assert "RETAINER" in result.recommendation

    def test_comparable(self):
        result = compare_models(hourly_rate=5000, monthly_hours=80, retainer_amount=390_000)
        assert "COMPARABLE" in result.recommendation

    def test_break_even_calculation(self):
        result = compare_models(hourly_rate=5000, monthly_hours=80, retainer_amount=400_000)
        assert abs(result.break_even_hours - 80.0) < 0.01

    def test_effective_rate(self):
        result = compare_models(hourly_rate=5000, monthly_hours=80, retainer_amount=400_000)
        assert abs(result.retainer_effective_rate - 5000.0) < 0.01

    def test_returns_frozen_dataclass(self):
        result = compare_models(hourly_rate=5000, monthly_hours=80, retainer_amount=400_000)
        with pytest.raises(AttributeError):
            result.hourly_rate = 0


class TestBreakdownYear:

    def test_twelve_months(self):
        result = breakdown_year(
            hourly_rate=5000, hours_per_week=30, billable_weeks=46,
            annual_expenses=1_200_000,
        )
        assert len(result.months) == 12

    def test_annual_totals(self):
        result = breakdown_year(
            hourly_rate=5000, hours_per_week=30, billable_weeks=46,
            annual_expenses=1_200_000,
        )
        assert result.annual_gross == sum(m.gross_income for m in result.months)
        assert result.annual_taxes == sum(m.taxes for m in result.months)
        assert result.annual_net == result.annual_gross - result.annual_taxes - result.annual_expenses

    def test_with_tax(self):
        result = breakdown_year(
            hourly_rate=5000, hours_per_week=30, billable_weeks=46,
            annual_expenses=1_200_000, tax_rate=0.30,
        )
        assert result.annual_taxes > 0
        for m in result.months:
            assert m.taxes == round(m.gross_income * 0.30, 2)

    def test_months_off(self):
        result = breakdown_year(
            hourly_rate=5000, hours_per_week=30, billable_weeks=46,
            annual_expenses=0, months_off=[8],
        )
        assert result.months[7].gross_income == 0

    def test_cumulative_net(self):
        result = breakdown_year(
            hourly_rate=5000, hours_per_week=30, billable_weeks=46,
            annual_expenses=0,
        )
        running = 0
        for m in result.months:
            running += m.net_income
            assert abs(m.cumulative_net - round(running, 2)) < 0.01

    def test_monthly_average_net(self):
        result = breakdown_year(
            hourly_rate=5000, hours_per_week=30, billable_weeks=46,
            annual_expenses=0,
        )
        assert abs(result.monthly_average_net - result.annual_net / 12) < 0.01

    def test_zero_rate(self):
        result = breakdown_year(
            hourly_rate=0, hours_per_week=30, billable_weeks=46,
            annual_expenses=1_200_000,
        )
        assert result.annual_gross == 0
        assert result.annual_net == -1_200_000

    def test_returns_frozen_dataclass(self):
        result = breakdown_year(
            hourly_rate=5000, hours_per_week=30, billable_weeks=46,
            annual_expenses=0,
        )
        with pytest.raises(AttributeError):
            result.annual_gross = 0
