#!/usr/bin/env python3

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

from load_csv import load


def plot_campus_population(
    country_data_1: pd.Series,
    country_data_2: pd.Series
) -> None:
    """Plot population comparison between two countries.

    Args:
        country_data_1: pd.Series with population values indexed by year.
        country_data_2: pd.Series with population values indexed by year.
    """
    country_data_1[0:-50].plot(
        label=country_data_1.name,
        color="blue",
    )
    country_data_2[0:-50].plot(
        label=country_data_2.name,
        color="green",
    )

    x_ticks = range(1800, 2051, 40)
    y_ticks = range(20_000_000, 80_000_001, 20_000_000)

    plt.xticks(x_ticks)
    plt.yticks(y_ticks)
    plt.gca().yaxis.set_major_formatter(ticker.EngFormatter())

    plt.xlim(1790, 2060)
    plt.ylim(0, 70_000_000)

    plt.ylabel("Population")
    plt.xlabel("Year")
    plt.title("Population Projections")
    plt.legend(loc="lower right")

    plt.tight_layout()
    plt.show()


def convert_to_numbers(value: str) -> float:
    """Convert strings like '637K' or '3.11M' to numeric values.

    Args:
        value: String with K/M/B suffix, numeric value, or None.

    Returns:
        float: The converted numeric value.
    """
    if pd.isna(value) or isinstance(value, (int, float)):
        return value

    value = str(value).strip().upper()

    multipliers = {'K': 1e3, 'M': 1e6, 'B': 1e9}

    if value[-1] in multipliers:
        return float(value[:-1]) * multipliers[value[-1]]

    return float(value)


def main() -> None:
    """Load population data and display comparison for Belgium and France."""
    try:
        path = "population_total.csv"
        df = load(path).map(convert_to_numbers)

        belgium_data = df.loc["Belgium"]
        france_data = df.loc["France"]

        plot_campus_population(belgium_data, france_data)
    except (
        FileNotFoundError,
        ValueError,
        Exception
    ) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
