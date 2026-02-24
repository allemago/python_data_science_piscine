#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt


def ft_invert(img_array: np.ndarray) -> np.ndarray:
    """
    Invert the colors of an image.

    Args:
        img_array: Numpy array of shape (height, width, 3).

    Returns:
        Numpy array with inverted pixel values (255 - original).
    """
    img_invert = 255 - img_array

    plt.imshow(img_invert)
    plt.show()

    return img_invert


def ft_red(img_array: np.ndarray) -> np.ndarray:
    """
    Keep only the red channel of an image.

    Args:
        img_array: Numpy array of shape (height, width, 3).

    Returns:
        Numpy array with only the red channel, others set to 0.
    """
    img_red = np.copy(img_array)

    img_red[:, :, 1] = 0
    img_red[:, :, 2] = 0

    plt.imshow(img_red)
    plt.show()

    return img_red


def ft_green(img_array: np.ndarray) -> np.ndarray:
    """
    Keep only the green channel of an image.

    Args:
        img_array: Numpy array of shape (height, width, 3).

    Returns:
        Numpy array with only the green channel, others set to 0.
    """
    img_green = np.copy(img_array)

    img_green[:, :, 0] = 0
    img_green[:, :, 2] = 0

    plt.imshow(img_green)
    plt.show()

    return img_green


def ft_blue(img_array: np.ndarray) -> np.ndarray:
    """
    Keep only the blue channel of an image.

    Args:
        img_array: Numpy array of shape (height, width, 3).

    Returns:
        Numpy array with only the blue channel, others set to 0.
    """
    img_blue = np.copy(img_array)

    img_blue[:, :, 0] = 0
    img_blue[:, :, 1] = 0

    plt.imshow(img_blue)
    plt.show()

    return img_blue


def ft_grey(img_array: np.ndarray) -> np.ndarray:
    """
    Convert an image to grayscale.

    Args:
        img_array: Numpy array of shape (height, width, 3).

    Returns:
        Numpy array with all channels set to the mean pixel value.
    """
    img_grey = np.copy(img_array)

    grey = img_grey.mean(axis=2)
    img_grey[:, :, 0] = grey
    img_grey[:, :, 1] = grey
    img_grey[:, :, 2] = grey

    plt.imshow(img_grey)
    plt.show()

    return img_grey
