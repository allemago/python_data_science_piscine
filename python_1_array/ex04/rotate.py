#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt

from load_image import ft_load


def ft_transpose(img_array: np.ndarray) -> np.ndarray:
    """
    Transpose a single-channel image array by swapping rows and columns.

    Args:
        img_array: Numpy array of shape (height, width, 1) to transpose.

    Returns:
        A 2D numpy array of shape (width, height) with transposed pixels.
    """
    array_len = len(img_array[0])
    transposed_list = [
        [row[i] for row in img_array]
        for i in range(array_len)
    ]

    transposed_array = np.array(transposed_list)
    transposed_array = transposed_array[:, :, 0]
    img_shape = np.shape(transposed_array)
    print(f"\nNew shape after Transpose: {img_shape}")

    return transposed_array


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
    print(f"The shape of image is: {img_shape}")

    return img_crop


def main() -> None:
    """Load an image, crop it, transpose it and display the result."""
    try:
        path = "animal.jpeg"

        img_array = ft_load(path)
        img_crop = ft_crop_img(img_array)
        print(img_crop)

        img_transposed = ft_transpose(img_crop)
        print(img_transposed)

        plt.imshow(img_transposed, cmap="gray")
        plt.show()
    except (FileNotFoundError, Exception) as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
