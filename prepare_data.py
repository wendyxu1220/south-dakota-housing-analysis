"""Portfolio extension: extract December ZHVI observations from a Zillow state CSV."""
import argparse
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("source", help="Path to the original Zillow state-level single-family ZHVI CSV")
args = parser.parse_args()
raw = pd.read_csv(args.source)
state = raw.loc[raw["RegionName"].eq("South Dakota")]
if len(state) != 1:
    raise ValueError("Expected exactly one South Dakota record")
dates = [f"{year}-12-31" for year in range(2016, 2026)]
values = pd.to_numeric(state.iloc[0][dates], errors="raise")
if values.isna().any():
    raise ValueError("Missing December ZHVI observations")
output = pd.DataFrame({
    "YearEndData": pd.to_datetime(dates).strftime("%m/%d/%Y"),
    "AvgHomeValue": values.to_numpy().round(2),
})
output.to_csv(root / "SD_TenYearEnd_WendyXu.csv", index=False)
