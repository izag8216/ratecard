# Usage Guide

## Installation

```bash
pip install ratecard
```

## Commands

### calc - Calculate Your Rate

Reverse-engineer your hourly rate from your desired income, expenses, and available time.

```bash
ratecard calc --income 8000000 --expenses 1200000 --tax 0.30 --weeks 46 --hours 30 --buffer 10
```

The formula:

```
gross = (income + expenses) * buffer / (1 - tax_rate)
hourly = gross / (weeks * hours_per_week)
```

### judge - Evaluate a Project

Check if a fixed-bid project pays above your rate.

```bash
ratecard judge --fixed 500000 --hours 120 --rate 5000
```

Output includes effective rate, margin percentage, and a recommendation:
- TAKE IT (20%+ margin)
- ACCEPTABLE (0-20% margin)
- CAUTION (-20% to 0% margin)
- PASS (below -20%)

### compare - Billing Model Comparison

Compare hourly billing vs monthly retainer.

```bash
ratecard compare --hourly 5000 --retainer 200000 --hours-month 50
```

Shows monthly gross for each model, effective retainer rate, and break-even hours.

### breakdown - Annual Simulation

Full year month-by-month income simulation.

```bash
ratecard breakdown --rate 5000 --year 2026 --expenses 1200000 --tax 0.30 --months-off 8 --months-off 12
```

Shows gross, taxes, expenses, net, and cumulative net for each month.
