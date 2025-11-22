#!/usr/bin/env python3

"""13-week rolling cash flow calculator.

Usage examples (from this repo root):

1) Using the CSV template (recommended):

   python cashflow.py --mode csv --input cashflow_template.csv --starting-cash 10000

   Edit ``cashflow_template.csv`` first so that each week's ``cash_in`` and ``cash_out``
   reflect your forecast.

2) Using the built-in sample data (for quick testing):

   python cashflow.py --mode sample --starting-cash 10000

3) Exporting results to another CSV (works with either data source):

   python cashflow.py --mode csv --input cashflow_template.csv --starting-cash 10000 \
       --output-csv cashflow_output.csv

4) Plotting the ending cash balance over time (requires ``matplotlib``):

   python cashflow.py --mode csv --input cashflow_template.csv --starting-cash 10000 \
       --plot

This script only uses the Python standard library by default. Plotting is
optional and requires the third-party ``matplotlib`` package.
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List


@dataclass
class WeeklyFlow:
    week: str
    cash_in: float
    cash_out: float


@dataclass
class WeeklyResult(WeeklyFlow):
    starting_cash: float
    net_change: float
    ending_cash: float


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="13-week rolling cash flow calculator",
    )
    parser.add_argument(
        "--mode",
        choices=["csv", "sample"],
        default="csv",
        help=(
            "Data source: 'csv' to read from a CSV file, "
            "'sample' to use the hard-coded example data in this script. "
            "Default is 'csv'."
        ),
    )
    parser.add_argument(
        "--input",
        type=str,
        help=(
            "Path to CSV file when --mode=csv. "
            "Expected columns: week,cash_in,cash_out"
        ),
    )
    parser.add_argument(
        "--starting-cash",
        type=float,
        help=(
            "Starting cash balance at the beginning of the first week. "
            "If omitted, you will be prompted interactively."
        ),
    )
    parser.add_argument(
        "--output-csv",
        type=str,
        help=(
            "Optional path to write the computed 13-week results as a CSV file. "
            "If omitted, results are only printed to the console."
        ),
    )
    parser.add_argument(
        "--plot",
        action="store_true",
        help=(
            "If set, plot the ending cash balance over the 13 weeks using matplotlib. "
            "This requires the third-party 'matplotlib' package to be installed."
        ),
    )
    return parser.parse_args()


def prompt_for_starting_cash() -> float:
    while True:
        raw = input("Enter starting cash balance (e.g. 10000): ").strip()
        try:
            value = float(raw)
        except ValueError:
            print("Could not parse a number. Please try again.")
            continue
        return value


def read_weeks_from_csv(path: Path) -> List[WeeklyFlow]:
    if not path.is_file():
        raise FileNotFoundError(f"CSV file not found: {path}")

    weeks: List[WeeklyFlow] = []

    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        expected_fields = {"week", "cash_in", "cash_out"}
        missing = expected_fields - set(reader.fieldnames or [])
        if missing:
            raise ValueError(
                "CSV is missing required columns: " + ", ".join(sorted(missing))
            )

        for row in reader:
            # Skip completely empty lines
            if not any((row.get("week") or "").strip(), (row.get("cash_in") or "").strip(), (row.get("cash_out") or "").strip()):
                continue

            week_label = (row.get("week") or "").strip() or f"Week {len(weeks) + 1}"
            try:
                cash_in = float((row.get("cash_in") or "0").replace(",", ""))
                cash_out = float((row.get("cash_out") or "0").replace(",", ""))
            except ValueError as exc:
                raise ValueError(
                    f"Could not parse cash_in/cash_out as numbers in row {len(weeks)+2}. "
                    f"Make sure they only contain digits, optional decimal point, and commas."
                ) from exc

            weeks.append(WeeklyFlow(week=week_label, cash_in=cash_in, cash_out=cash_out))

    if not weeks:
        raise ValueError("CSV contained no data rows.")

    return weeks


def sample_weeks() -> List[WeeklyFlow]:
    """Built-in example data for quick testing.

    You can modify this list directly if you prefer editing data in code
    instead of using the CSV file.
    """

    data: List[WeeklyFlow] = []
    for i in range(1, 14):  # Weeks 1–13
        data.append(
            WeeklyFlow(
                week=f"Week {i}",
                cash_in=0.0,
                cash_out=0.0,
            )
        )
    return data


def compute_rolling_cash(
    weeks: Iterable[WeeklyFlow],
    starting_cash: float,
) -> List[WeeklyResult]:
    results: List[WeeklyResult] = []
    current_cash = float(starting_cash)

    for w in weeks:
        net = w.cash_in - w.cash_out
        ending = current_cash + net
        results.append(
            WeeklyResult(
                week=w.week,
                cash_in=w.cash_in,
                cash_out=w.cash_out,
                starting_cash=current_cash,
                net_change=net,
                ending_cash=ending,
            )
        )
        current_cash = ending

    return results


def format_currency(value: float) -> str:
    return f"{value:,.2f}"


def write_results_to_csv(path: Path, results: List[WeeklyResult]) -> None:
    """Write computed results to a CSV file.

    Columns: week, starting_cash, cash_in, cash_out, net_change, ending_cash
    """

    fieldnames = [
        "week",
        "starting_cash",
        "cash_in",
        "cash_out",
        "net_change",
        "ending_cash",
    ]

    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in results:
            writer.writerow(
                {
                    "week": r.week,
                    "starting_cash": f"{r.starting_cash:.2f}",
                    "cash_in": f"{r.cash_in:.2f}",
                    "cash_out": f"{r.cash_out:.2f}",
                    "net_change": f"{r.net_change:.2f}",
                    "ending_cash": f"{r.ending_cash:.2f}",
                }
            )


def print_table(results: List[WeeklyResult]) -> None:
    headers = [
        "Week",
        "Starting Cash",
        "Cash In",
        "Cash Out",
        "Net Change",
        "Ending Cash",
    ]

    rows = []
    for r in results:
        rows.append(
            [
                r.week,
                format_currency(r.starting_cash),
                format_currency(r.cash_in),
                format_currency(r.cash_out),
                format_currency(r.net_change),
                format_currency(r.ending_cash),
            ]
        )

    # Compute simple column widths
    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(cell)))

    def fmt_row(cells):
        return "  ".join(str(c).rjust(col_widths[i]) for i, c in enumerate(cells))

    print()
    print(fmt_row(headers))
    print(fmt_row(["-" * w for w in col_widths]))
    for row in rows:
        print(fmt_row(row))
    print()

    if results:
        print("Final ending cash after", len(results), "weeks:", format_currency(results[-1].ending_cash))


def main() -> None:
    args = parse_args()

    starting_cash = args.starting_cash if args.starting_cash is not None else prompt_for_starting_cash()

    if args.mode == "csv":
        if not args.input:
            raise SystemExit("--input is required when --mode=csv")
        weeks = read_weeks_from_csv(Path(args.input))
    else:
        weeks = sample_weeks()

    results = compute_rolling_cash(weeks, starting_cash)
    print_table(results)

    # Optional CSV export
    if args.output_csv:
        output_path = Path(args.output_csv)
        write_results_to_csv(output_path, results)
        print(f"Results written to CSV: {output_path}")

    # Optional plot of ending cash over time
    if args.plot:
        try:
            import matplotlib.pyplot as plt  # type: ignore[import]
        except ImportError:
            print(
                "Plotting requested but matplotlib is not installed. "
                "Install it with 'pip install matplotlib' and try again."
            )
        else:
            weeks_labels = [r.week for r in results]
            ending_balances = [r.ending_cash for r in results]

            plt.figure(figsize=(10, 5))
            plt.plot(range(1, len(ending_balances) + 1), ending_balances, marker="o")
            plt.xticks(range(1, len(weeks_labels) + 1), weeks_labels, rotation=45, ha="right")
            plt.xlabel("Week")
            plt.ylabel("Ending Cash")
            plt.title("13-Week Rolling Cash Balance")
            plt.tight_layout()
            plt.grid(True, linestyle="--", alpha=0.5)
            plt.show()


if __name__ == "__main__":
    main()
