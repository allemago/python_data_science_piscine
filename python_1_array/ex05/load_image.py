#!/usr/bin/env python3

from PIL import Image
import numpy as np


def ft_load(path: str) -> np.ndarray:
    """
    Load an image file and return it as an RGB numpy array.

    Args:
        path: Path to the image file.

    Returns:
        Numpy array of shape (height, width, 3) representing the RGB image.
    """
    with Image.open(path) as img:
        if img.mode != "RGB":
            img = img.convert("RGB")
        img_array = np.array(img)
        img_shape = np.shape(img_array)
        print(f"The shape of image is: {img_shape}")
        print(img_array)

    return img_array
