#!/usr/bin/env python3
from load_image import ft_load

import matplotlib.pyplot as plt
import numpy as np


def find_zone(img_array: np.ndarray) -> tuple[int, int]:
    """
    Find the top-left coordinates of a 400x400 zone to crop.

    Args:
        img_array: Numpy array of shape (height, width, channels).

    Returns:
        A tuple (y, x) with the coordinates of the top-left corner.
    """
    target = [167, 180, 194]
    height, width, _ = img_array.shape

    for y in range(height - 400):
        for x in range(width - 400):
            if np.array_equal(img_array[y, x:x+3, 0], target):
                return y, x

    center_y = (height - 400) // 2
    center_x = (width - 400) // 2
    return center_y, center_x


def ft_crop_img(img_array: np.ndarray) -> np.ndarray:
    """
    Extract a 400x400 grayscale patch from the image.

    Args:
        img_array: Numpy array of shape (height, width, channels).

    Returns:
        Numpy array of shape (400, 400, 1) containing the cropped zone.
    """
    y, x = find_zone(img_array)
    img_crop = img_array[y:y+400, x:x+400, 0:1]
    img_shape = np.shape(img_crop)
    print(f"\nNew shape after slicing: {img_shape}")

    return img_crop


def main() -> None:
    """Load an image, extract a zoomed patch and display it."""
    try:
        path = "animal.jpeg"
        img_array = ft_load(path)
        print(img_array)
        zoomed = ft_crop_img(img_array)
        print(zoomed)
        plt.imshow(zoomed[:, :, 0], cmap="gray")
        plt.show()
    except (FileNotFoundError, Exception) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
