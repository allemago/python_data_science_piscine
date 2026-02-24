#!/usr/bin/env python3

from typing import Any


def calculate_mean(values) -> float:
    """Calculate the arithmetic mean of a list of values.

    Args:
        values: List of numeric values.

    Returns:
        The arithmetic mean as a float.
    """
    return sum(values) / len(values)


def calculate_median(values) -> int | float:
    """Calculate the median of a sorted list of values.

    Args:
        values: Sorted list of numeric values.

    Returns:
        The median value. Returns the average of two middle values
        if the list has an even number of elements.
    """
    values_len = len(values)

    if values_len % 2 == 0:
        median1 = values[values_len // 2]
        median2 = values[values_len // 2 - 1]
        median = (median1 + median2) / 2
    else:
        median = values[values_len // 2]

    return median


def calculate_quartile(values) -> list[float]:
    """Calculate the first (25%) and third (75%) quartiles.

    Args:
        values: Sorted list of numeric values.

    Returns:
        A list containing [Q1, Q3] as floats.
    """
    len_values = len(values)

    q1_index = len_values // 4
    q3_index = len_values * 3 // 4

    if len_values % 4 == 0:
        q1 = (values[q1_index - 1] + values[q1_index]) / 2
        q3 = (values[q3_index - 1] + values[q3_index]) / 2
    else:
        q1 = values[q1_index]
        q3 = values[q3_index]

    return [float(q1), float(q3)]


def calculate_variance(values) -> float:
    """Calculate the population variance of a list of values.

    Args:
        values: List of numeric values.

    Returns:
        The population variance as a float.
    """
    mean = calculate_mean(values)

    differences = [(value - mean) for value in values]

    sqr_diff = [diff**2 for diff in differences]
    sum_sqr_diff = sum(sqr_diff)

    variance = sum_sqr_diff / (len(values))

    return variance


def calculate_standard_deviation(values) -> float:
    """Calculate the population standard deviation of a list of values.

    Args:
        values: List of numeric values.

    Returns:
        The population standard deviation as a float.
    """
    variance = calculate_variance(values)

    return variance**0.5


def validate_args(args: list, kwargs_len: int) -> list[int | float]:
    """Validate arguments and return sorted numeric values.

    Args:
        args: List of values to validate.
        kwargs_len: Number of keyword arguments (used for error message).

    Returns:
        A sorted list of numeric values.
    """
    if len(args) == 0:
        raise TypeError("ERROR\n" * kwargs_len)

    all_numbers = all([isinstance(value, (int, float)) for value in args])

    if not all_numbers:
        raise TypeError("Error: 'args' must be numbers.\n")

    return sorted(args)


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Calculate and print statistics based on kwargs requests.

    Args:
        *args: Numeric values to compute statistics on.
        **kwargs: Statistics to compute. Valid values are "mean",
            "median", "quartile", "std", and "var".

    Returns:
        None. Results are printed to stdout.
    """
    try:
        sorted_values = validate_args(args, len(kwargs))
    except TypeError as e:
        print(e, end="")
        return

    for _, value in kwargs.items():
        match value:
            case "mean":
                print(f"mean : {calculate_mean(sorted_values)}")
            case "median":
                print(f"median : {calculate_median(sorted_values)}")
            case "quartile":
                print(f"quartile : {calculate_quartile(sorted_values)}")
            case "std":
                print(f"std : {calculate_standard_deviation(sorted_values)}")
            case "var":
                print(f"var : {calculate_variance(sorted_values)}")
