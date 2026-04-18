# API Reference

## `ratecard.calculator`

### `calc_rate()`

```python
def calc_rate(
    target_income: float,
    annual_expenses: float,
    billable_weeks: int = 46,
    hours_per_week: float = 30,
    tax_rate: float = 0.0,
    buffer_percent: float = 10.0,
) -> RateResult
```

Returns a `RateResult` dataclass with: `hourly_rate`, `daily_rate`, `monthly_rate`, `annual_gross`, `annual_net`, `annual_expenses`, `annual_taxes`, `billable_hours_per_week`, `billable_weeks`.

### `judge_project()`

```python
def judge_project(
    fixed_price: float,
    estimated_hours: float,
    your_rate: float,
    expenses: float = 0.0,
) -> JudgeResult
```

Returns a `JudgeResult` dataclass with: `fixed_price`, `estimated_hours`, `effective_hourly_rate`, `your_hourly_rate`, `difference`, `margin_percent`, `recommendation`.

### `compare_models()`

```python
def compare_models(
    hourly_rate: float,
    monthly_hours: float,
    retainer_amount: float,
) -> CompareResult
```

Returns a `CompareResult` dataclass with: `hourly_rate`, `monthly_hours`, `hourly_monthly_gross`, `retainer_monthly`, `retainer_effective_rate`, `break_even_hours`, `recommendation`.

### `breakdown_year()`

```python
def breakdown_year(
    hourly_rate: float,
    hours_per_week: float,
    billable_weeks: int,
    annual_expenses: float,
    tax_rate: float = 0.0,
    months_off: list[int] | None = None,
) -> BreakdownResult
```

Returns a `BreakdownResult` dataclass with: `annual_gross`, `annual_taxes`, `annual_expenses`, `annual_net`, `monthly_average_net`, `months` (list of `MonthlyBreakdown`).

## `ratecard.display`

### `format_currency()`

```python
def format_currency(value: float, symbol: str = "$") -> str
```

Format a number as currency string.

### Display Functions

- `display_rate(result, console)` -- Display rate calculation
- `display_judge(result, console)` -- Display project evaluation
- `display_compare(result, console)` -- Display model comparison
- `display_breakdown(result, console)` -- Display annual breakdown

All accept an optional `rich.console.Console` instance.
