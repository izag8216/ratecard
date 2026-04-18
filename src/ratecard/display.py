"""Rich display formatting for ratecard output."""

from __future__ import annotations

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from .calculator import BreakdownResult, CompareResult, JudgeResult, RateResult
from .config import MONTH_NAMES


def format_currency(value: float, symbol: str = "$") -> str:
    if value < 0:
        return f"-{symbol}{abs(value):,.2f}"
    return f"{symbol}{value:,.2f}"


def display_rate(result: RateResult, console: Console | None = None) -> None:
    console = console or Console()

    table = Table(title="Calculated Rates", show_header=False)
    table.add_column("Metric", style="bold cyan")
    table.add_column("Value", style="bold green", justify="right")

    table.add_row("Hourly Rate", format_currency(result.hourly_rate))
    table.add_row("Daily Rate (8h)", format_currency(result.daily_rate))
    table.add_row("Monthly Rate (4 weeks)", format_currency(result.monthly_rate))
    table.add_row("Annual Gross", format_currency(result.annual_gross))
    table.add_row("Annual Expenses", format_currency(result.annual_expenses))
    table.add_row("Annual Taxes", format_currency(result.annual_taxes))
    table.add_row("Annual Net", format_currency(result.annual_net))
    table.add_row("Billable Hours/Week", str(result.billable_hours_per_week))
    table.add_row("Billable Weeks", str(result.billable_weeks))

    console.print()
    console.print(table)
    console.print()


def display_judge(result: JudgeResult, console: Console | None = None) -> None:
    console = console or Console()

    if result.margin_percent >= 20:
        color, icon = "green", "++"
    elif result.margin_percent >= 0:
        color, icon = "yellow", "+"
    elif result.margin_percent >= -20:
        color, icon = "dark_orange", "-"
    else:
        color, icon = "red", "--"

    table = Table(title="Project Evaluation", show_header=False)
    table.add_column("Metric", style="bold cyan")
    table.add_column("Value", justify="right")

    table.add_row("Fixed Price", format_currency(result.fixed_price))
    table.add_row("Estimated Hours", f"{result.estimated_hours:.1f}h")
    table.add_row("Effective Rate", format_currency(result.effective_hourly_rate) + "/h")
    table.add_row("Your Rate", format_currency(result.your_hourly_rate) + "/h")
    table.add_row("Difference", f"[{color}]{format_currency(result.difference)}/h[/{color}]")
    table.add_row("Margin", f"[{color}]{result.margin_percent:+.1f}%[/{color}]")

    console.print()
    console.print(table)
    console.print()

    rec_panel = Panel(
        Text(f" {icon} {result.recommendation}", style=f"bold {color}"),
        title="Recommendation",
        border_style=color,
    )
    console.print(rec_panel)
    console.print()


def display_compare(result: CompareResult, console: Console | None = None) -> None:
    console = console or Console()

    table = Table(title="Hourly vs Retainer")
    table.add_column("Metric", style="bold cyan")
    table.add_column("Hourly", justify="right")
    table.add_column("Retainer", justify="right")

    table.add_row(
        "Monthly Gross",
        format_currency(result.hourly_monthly_gross),
        format_currency(result.retainer_monthly),
    )
    table.add_row(
        "Effective Rate",
        format_currency(result.hourly_rate) + "/h",
        format_currency(result.retainer_effective_rate) + "/h",
    )
    table.add_row("Break-Even Hours", "-", f"{result.break_even_hours:.1f}h")

    console.print()
    console.print(table)
    console.print()

    rec_panel = Panel(
        Text(f" {result.recommendation}", style="bold"),
        title="Recommendation",
        border_style="blue",
    )
    console.print(rec_panel)
    console.print()


def display_breakdown(result: BreakdownResult, console: Console | None = None) -> None:
    console = console or Console()

    table = Table(title="Annual Breakdown")
    table.add_column("Month", style="bold cyan")
    table.add_column("Gross", justify="right")
    table.add_column("Taxes", justify="right")
    table.add_column("Expenses", justify="right")
    table.add_column("Net", justify="right")
    table.add_column("Cumulative", justify="right")

    for m in result.months:
        net_style = "green" if m.net_income >= 0 else "red"
        cum_style = "green" if m.cumulative_net >= 0 else "red"
        table.add_row(
            MONTH_NAMES.get(m.month, str(m.month)),
            format_currency(m.gross_income),
            format_currency(m.taxes),
            format_currency(m.expenses),
            f"[{net_style}]{format_currency(m.net_income)}[/{net_style}]",
            f"[{cum_style}]{format_currency(m.cumulative_net)}[/{cum_style}]",
        )

    table.add_section()
    table.add_row(
        "[bold]TOTAL[/bold]",
        f"[bold]{format_currency(result.annual_gross)}[/bold]",
        f"[bold]{format_currency(result.annual_taxes)}[/bold]",
        f"[bold]{format_currency(result.annual_expenses)}[/bold]",
        f"[bold green]{format_currency(result.annual_net)}[/bold green]",
        "",
    )

    console.print()
    console.print(table)
    console.print()

    summary = Table(show_header=False)
    summary.add_column("Metric", style="bold")
    summary.add_column("Value", style="bold green", justify="right")
    summary.add_row("Monthly Average Net", format_currency(result.monthly_average_net))
    console.print(summary)
    console.print()
