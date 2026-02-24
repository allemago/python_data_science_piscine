#!/usr/bin/env python3

import pandas as pd
import matplotlib.pyplot as plt

from load_csv import load


def plot_life_expectancy(country_data: pd.Series) -> None:
    """Plot life expectancy over time for a country.

    Args:
        country_data: pd.Series with life expectancy values indexed by
            year. The Series name is used as the country label.
    """
    country_data.plot()

    plt.xticks(range(1800, 2101, 40))

    title = (
        f"{country_data.name} "
        f"Life Expectancy Projections"
    )
    plt.title(title)
    plt.ylabel("Life expectancy")
    plt.xlabel("Year")

    plt.show()


def main() -> None:
    """Load life expectancy data and display projection for France."""
    try:
        path = "life_expectancy_years.csv"
        df = load(path)

        france_data = df.loc["France"]

        plot_life_expectancy(france_data)
    except (
        FileNotFoundError,
        ValueError,
        Exception
    ) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
