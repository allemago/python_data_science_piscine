#!/usr/bin/env python3

from load_csv import load

try:
    print(load("life_expectancy_years.csv"))
except (
    FileNotFoundError,
    ValueError,
    Exception
) as e:
    print(f"Error: {e}")
