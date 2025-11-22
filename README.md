# 13-Week Rolling Cash Flow Calculator

This project provides a simple 13-week rolling cash flow calculator implemented as a Python command-line script.

It supports two ways of providing weekly data:
- **CSV file** (recommended) using the included `cashflow_template.csv`
- **Data embedded in the Python script** (for users comfortable editing code)

The script can:
- Compute the weekly starting cash, net change, and ending cash over 13 weeks
- Optionally export the results to a new CSV file
- Optionally plot the ending cash balance over time (requires `matplotlib`)

## Files

- `cashflow.py` – main Python script for the calculator
- `cashflow_template.csv` – 13-row template (Weeks 1–13) for user input
- `WARP.md` – Warp-specific instructions for agents (used by Warp, not required to run the tool)

## Prerequisites

- Python 3.x installed and available on your PATH
- (Optional) `matplotlib` for plotting:

```bash
pip install matplotlib
```

## Using the CSV template (recommended)

1. Open `cashflow_template.csv` in Excel or a text editor.
2. For each row (Week 1–13), fill in:
   - `week` – label (you may keep `Week 1`, `Week 2`, etc., or rename)
   - `cash_in` – projected cash inflows for that week
   - `cash_out` – projected cash outflows for that week

   Do **not** change the header names: `week,cash_in,cash_out`.

3. From the project directory, run:

```bash
python cashflow.py --mode csv --input cashflow_template.csv --starting-cash 10000
```

If you omit `--starting-cash`, the script will prompt you interactively.

### Exporting results to a CSV

To save the computed 13-week schedule to another CSV (for example, to open in Excel):

```bash
python cashflow.py --mode csv --input cashflow_template.csv --starting-cash 10000 \
  --output-csv cashflow_output.csv
```

The output CSV will contain:
- `week`
- `starting_cash`
- `cash_in`
- `cash_out`
- `net_change`
- `ending_cash`

### Plotting the ending cash balance (optional)

If you have `matplotlib` installed, you can visualize the ending cash balance over the 13 weeks:

```bash
python cashflow.py --mode csv --input cashflow_template.csv --starting-cash 10000 \
  --plot
```

You can combine CSV export and plotting in a single run:

```bash
python cashflow.py --mode csv --input cashflow_template.csv --starting-cash 10000 \
  --output-csv cashflow_output.csv \
  --plot
```

## Using embedded data in the script

If you prefer not to work with CSV, you can edit the data directly in `cashflow.py`:

- Locate the `sample_weeks()` function.
- Change the `cash_in` and `cash_out` values for each week to match your forecast.

Then run:

```bash
python cashflow.py --mode sample --starting-cash 10000
```

This uses the hard-coded data in `sample_weeks()` instead of reading from the CSV template.
