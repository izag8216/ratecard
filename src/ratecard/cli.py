"""CLI entry point for ratecard."""

from __future__ import annotations

import click
from rich.console import Console

from .calculator import breakdown_year, calc_rate, compare_models, judge_project
from .display import display_breakdown, display_compare, display_judge, display_rate


@click.group()
@click.version_option(version="0.1.0")
def cli():
    """ratecard -- Rate Calculator & Profitability Analyzer.

    Reverse-calculate your optimal hourly rate, evaluate fixed-bid projects,
    compare billing models, and simulate annual income.
    """
    pass


@cli.command()
@click.option("--income", "-i", type=float, required=True, help="Target annual net income")
@click.option("--expenses", "-e", type=float, default=0, help="Annual business expenses")
@click.option("--weeks", "-w", type=int, default=46, help="Billable weeks per year (default: 46)")
@click.option("--hours", "-h", type=float, default=30, help="Billable hours per week (default: 30)")
@click.option("--tax", "-t", type=float, default=0, help="Tax rate as decimal (e.g. 0.30)")
@click.option("--buffer", "-b", type=float, default=10, help="Safety buffer percentage (default: 10)")
def calc(income, expenses, weeks, hours, tax, buffer):
    """Calculate your optimal hourly rate from target income."""
    console = Console()
    try:
        result = calc_rate(
            target_income=income,
            annual_expenses=expenses,
            billable_weeks=weeks,
            hours_per_week=hours,
            tax_rate=tax,
            buffer_percent=buffer,
        )
        display_rate(result, console)
    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        raise SystemExit(1)


@cli.command()
@click.option("--fixed", "-f", type=float, required=True, help="Fixed bid amount")
@click.option("--hours", "-h", type=float, required=True, help="Estimated hours to complete")
@click.option("--rate", "-r", type=float, required=True, help="Your standard hourly rate")
@click.option("--expenses", "-e", type=float, default=0, help="Project-specific expenses")
def judge(fixed, hours, rate, expenses):
    """Evaluate whether a fixed-bid project is worth taking."""
    console = Console()
    try:
        result = judge_project(
            fixed_price=fixed,
            estimated_hours=hours,
            your_rate=rate,
            expenses=expenses,
        )
        display_judge(result, console)
    except ValueError as e:
        console.print(f"[red]Error:[/red] {e}")
        raise SystemExit(1)


@cli.command()
@click.option("--hourly", "-r", type=float, required=True, help="Your hourly rate")
@click.option("--retainer", "-R", type=float, required=True, help="Monthly retainer amount")
@click.option("--hours-month", "-h", type=float, required=True, help="Expected monthly hours")
def compare(hourly, retainer, hours_month):
    """Compare hourly billing vs retainer model."""
    console = Console()
    result = compare_models(
        hourly_rate=hourly,
        monthly_hours=hours_month,
        retainer_amount=retainer,
    )
    display_compare(result, console)


@cli.command()
@click.option("--rate", "-r", type=float, required=True, help="Your hourly rate")
@click.option("--year", "-y", type=int, required=True, help="Year to simulate")
@click.option("--hours", "-h", type=float, default=30, help="Billable hours per week")
@click.option("--weeks", "-w", type=int, default=46, help="Billable weeks per year")
@click.option("--expenses", "-e", type=float, default=0, help="Annual business expenses")
@click.option("--tax", "-t", type=float, default=0, help="Tax rate as decimal")
@click.option("--months-off", "-o", multiple=True, type=int, help="Months off (1-12), repeatable")
def breakdown(rate, year, hours, weeks, expenses, tax, months_off):
    """Simulate full year income breakdown by month."""
    console = Console()
    result = breakdown_year(
        hourly_rate=rate,
        hours_per_week=hours,
        billable_weeks=weeks,
        annual_expenses=expenses,
        tax_rate=tax,
        months_off=list(months_off) if months_off else None,
    )
    display_breakdown(result, console)


def main():
    cli()


if __name__ == "__main__":
    main()
