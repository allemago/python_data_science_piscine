#!/usr/bin/env python3

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

from load_csv import load


def plot_campus_population(
    file_1_data: pd.Series,
    file_2_data: pd.Series
) -> None:
    """Plot correlation between life expectancy and GDP per capita.

    Args:
        file_1_data: pd.Series with life expectancy indexed by country.
        file_2_data: pd.Series with GDP per capita indexed by country.
    """
    data_df = pd.merge(
        file_1_data,
        file_2_data,
        on="country",
        suffixes=("_life_expectancy", "_income_per_person")
    )

    data_df.plot(
        kind="scatter",
        x=data_df.columns[1],
        y=data_df.columns[0],
    )

    plt.xscale("log")
    plt.xticks([300, 1000, 10_000])
    plt.gca().xaxis.set_major_formatter(ticker.EngFormatter())

    plt.ylabel("Life Expectancy")
    plt.xlabel("Gross domestic product")
    plt.title("1900")

    plt.tight_layout()
    plt.show()


def get_year(
    data_df: pd.DataFrame,
    year: int
) -> pd.Series:
    """Extract data for a specific year from the DataFrame.

    Args:
        data_df: pd.DataFrame with years as columns and countries as index.
        year: The year to extract.

    Returns:
        pd.Series: Data for the specified year, indexed by country.
    """
    year_data = data_df.loc[:, year]
    return year_data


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
    """Load data and display life expectancy vs GDP scatter plot for 1900."""
    try:
        path_1 = "life_expectancy_years.csv"
        path_2 = "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
        df_1 = load(path_1)
        df_2 = load(path_2).map(convert_to_numbers)

        life_expectancy_data = get_year(df_1, 1900)
        income_data = get_year(df_2, 1900)

        plot_campus_population(life_expectancy_data, income_data)
    except (FileNotFoundError, Exception) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
