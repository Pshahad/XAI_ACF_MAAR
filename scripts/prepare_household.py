"""Build the Household input file used by the notebook (Cell 12).

Download "Individual Household Electric Power Consumption" from the UCI Machine
Learning Repository (https://archive.ics.uci.edu/dataset/235), unzip it, and run:

    python scripts/prepare_household.py household_power_consumption.txt household_minute.csv

Then point the notebook to the output, either by editing HOUSEHOLD_PATH in Cell 1
or by setting the environment variable XAI_DATA_PATH.

The raw file is semicolon-separated, with separate Date (dd/mm/yyyy) and Time
columns and '?' for missing readings. The output has one row per minute with the
two columns the notebook reads: Date_Time and Global_active_power (kW). Missing
readings stay empty; the notebook drops days with more than 60 missing minutes and
interpolates shorter gaps. Cell 12 should report 1,440 complete days
(2006-12-17 -> 2010-11-25).
"""
import sys

import pandas as pd


def main(src: str, dst: str) -> None:
    raw = pd.read_csv(src, sep=";", na_values=["?"], low_memory=False,
                      usecols=["Date", "Time", "Global_active_power"])
    out = pd.DataFrame({
        "Date_Time": pd.to_datetime(raw["Date"] + " " + raw["Time"], format="%d/%m/%Y %H:%M:%S"),
        "Global_active_power": pd.to_numeric(raw["Global_active_power"], errors="coerce"),
    })
    out.to_csv(dst, index=False)
    print(f"Wrote {len(out):,} rows ({out['Date_Time'].min()} -> {out['Date_Time'].max()}), "
          f"{out['Global_active_power'].isna().sum():,} missing readings, to {dst}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: python prepare_household.py <household_power_consumption.txt> <output.csv>")
    main(sys.argv[1], sys.argv[2])
