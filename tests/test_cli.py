"""Tests for CLI interface."""

from click.testing import CliRunner

from ratecard.cli import cli


class TestCalcCommand:

    def test_basic_calc(self):
        runner = CliRunner()
        result = runner.invoke(cli, ["calc", "--income", "5000000"])
        assert result.exit_code == 0
        assert "Hourly Rate" in result.output

    def test_with_all_options(self):
        runner = CliRunner()
        result = runner.invoke(cli, [
            "calc", "--income", "8000000",
            "--expenses", "1200000",
            "--weeks", "46",
            "--hours", "30",
            "--tax", "0.30",
            "--buffer", "10",
        ])
        assert result.exit_code == 0
        assert "Calculated Rates" in result.output

    def test_missing_income(self):
        runner = CliRunner()
        result = runner.invoke(cli, ["calc"])
        assert result.exit_code != 0


class TestJudgeCommand:

    def test_basic_judge(self):
        runner = CliRunner()
        result = runner.invoke(cli, [
            "judge", "--fixed", "500000",
            "--hours", "80",
            "--rate", "5000",
        ])
        assert result.exit_code == 0
        assert "Project Evaluation" in result.output

    def test_profitable_project(self):
        runner = CliRunner()
        result = runner.invoke(cli, [
            "judge", "--fixed", "800000",
            "--hours", "80",
            "--rate", "5000",
        ])
        assert result.exit_code == 0
        assert "TAKE IT" in result.output

    def test_missing_required(self):
        runner = CliRunner()
        result = runner.invoke(cli, ["judge", "--fixed", "500000"])
        assert result.exit_code != 0


class TestCompareCommand:

    def test_basic_compare(self):
        runner = CliRunner()
        result = runner.invoke(cli, [
            "compare", "--hourly", "5000",
            "--retainer", "200000",
            "--hours-month", "50",
        ])
        assert result.exit_code == 0
        assert "Hourly vs Retainer" in result.output

    def test_missing_required(self):
        runner = CliRunner()
        result = runner.invoke(cli, ["compare", "--hourly", "5000"])
        assert result.exit_code != 0


class TestBreakdownCommand:

    def test_basic_breakdown(self):
        runner = CliRunner()
        result = runner.invoke(cli, [
            "breakdown", "--rate", "5000",
            "--year", "2026",
        ])
        assert result.exit_code == 0
        assert "Annual Breakdown" in result.output

    def test_with_months_off(self):
        runner = CliRunner()
        result = runner.invoke(cli, [
            "breakdown", "--rate", "5000",
            "--year", "2026",
            "--months-off", "8",
            "--months-off", "12",
        ])
        assert result.exit_code == 0

    def test_missing_required(self):
        runner = CliRunner()
        result = runner.invoke(cli, ["breakdown", "--rate", "5000"])
        assert result.exit_code != 0


class TestVersionCommand:

    def test_version(self):
        runner = CliRunner()
        result = runner.invoke(cli, ["--version"])
        assert result.exit_code == 0
        assert "0.1.0" in result.output
