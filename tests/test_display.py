"""Tests for display formatting."""

from io import StringIO

from rich.console import Console

from ratecard.calculator import breakdown_year, calc_rate, compare_models, judge_project
from ratecard.display import (
    display_breakdown,
    display_compare,
    display_judge,
    display_rate,
    format_currency,
)


class TestFormatCurrency:

    def test_positive(self):
        assert format_currency(5000) == "$5,000.00"

    def test_negative(self):
        assert format_currency(-1000) == "-$1,000.00"

    def test_zero(self):
        assert format_currency(0) == "$0.00"

    def test_large_number(self):
        assert format_currency(10_000_000) == "$10,000,000.00"

    def test_custom_symbol(self):
        assert format_currency(5000, symbol="¥") == "¥5,000.00"


class TestDisplayRate:

    def test_renders_without_error(self):
        console = Console(file=StringIO(), width=120)
        result = calc_rate(target_income=5_000_000, annual_expenses=1_000_000)
        display_rate(result, console)
        assert "Hourly Rate" in console.file.getvalue()


class TestDisplayJudge:

    def test_renders_without_error(self):
        console = Console(file=StringIO(), width=120)
        result = judge_project(fixed_price=500_000, estimated_hours=80, your_rate=5000)
        display_judge(result, console)
        assert "Project Evaluation" in console.file.getvalue()


class TestDisplayCompare:

    def test_renders_without_error(self):
        console = Console(file=StringIO(), width=120)
        result = compare_models(hourly_rate=5000, monthly_hours=80, retainer_amount=400_000)
        display_compare(result, console)
        assert "Hourly vs Retainer" in console.file.getvalue()


class TestDisplayBreakdown:

    def test_renders_without_error(self):
        console = Console(file=StringIO(), width=120)
        result = breakdown_year(
            hourly_rate=5000, hours_per_week=30, billable_weeks=46,
            annual_expenses=1_200_000,
        )
        display_breakdown(result, console)
        output = console.file.getvalue()
        assert "Annual Breakdown" in output
        assert "January" in output
        assert "December" in output
