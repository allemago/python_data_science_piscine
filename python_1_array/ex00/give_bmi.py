#!/usr/bin/env python3.10

import numpy as np


def give_bmi(
    height: list[int | float], weight: list[int | float]
) -> list[int | float]:
    """
    Calculate the Body Mass Index from lists of heights and weights.

    Args:
        height: List of heights in meters.
        weight: List of weights in kilograms.

    Returns:
        List of BMI values calculated as weight / height².
    """
    if len(height) != len(weight):
        raise ValueError("lists must have the same size")

    if not height or not weight:
        raise ValueError("lists cannot be empty")

    if not all(isinstance(x, (int, float)) for x in height):
        raise TypeError("height must contain only int or float")

    if not all(isinstance(x, (int, float)) for x in weight):
        raise TypeError("weight must contain only int or float")

    np_height = np.array(height, dtype=float)
    np_weight = np.array(weight, dtype=float)

    if np.any(np_height <= 0) or np.any(np_weight <= 0):
        raise ValueError("height and weight must be positive")

    bmi = np_weight / (np_height ** 2)

    return bmi.tolist()


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """
    Check if BMI values exceed a given limit.

    Args:
        bmi: List of BMI values to check.
        limit: Threshold value to compare against.

    Returns:
        List of booleans, True if the BMI exceeds the limit, False otherwise.
    """
    np_above = np.greater(bmi, limit)
    return np_above.tolist()
