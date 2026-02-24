#!usr/bin/env python3.10

import os


def get_progress_bar(n: int, max: int, data_len: int) -> str:
    """
    Build a progress bar string sized to fit the terminal width.

    Args:
        n: Current iteration index (0-based).
        max: Total number of iterations.
        data_len: Length of status text already occupying the line.

    Returns:
        A progress bar string with block characters, or empty if no space.
    """
    blocks = ["▏", "▎", "▍", "▌", "▋", "▊", "▉", "█"]

    width = os.get_terminal_size().columns
    total_width = width - data_len
    if total_width <= 0:
        return ""

    progress = n / max
    filled = int(progress * total_width)
    fraction = (progress * total_width) - filled
    index = int(fraction * len(blocks))

    progress_bar = "█" * filled
    if filled < total_width:
        progress_bar += blocks[index]
        progress_bar += " " * (total_width - filled - 1)

    return "|" + progress_bar + "|"


def ft_tqdm(lst: range) -> None:
    """
    Yield items from a range while displaying a tqdm-like progress bar.

    Args:
        lst: The range to iterate over.

    Yields:
        Each element from lst, while updating progress on stdout.
    """
    if isinstance(lst, str):
        lst = range(len(lst))
    else:
        if not isinstance(lst, range):
            raise TypeError("object is not iterable")

    start_time = os.times().elapsed
    max = len(lst)

    for n in lst:
        percent = int(100 * (n + 1) / max)
        iters_left = max - (n + 1)
        current_time = os.times().elapsed
        duration = current_time - start_time
        minutes = f"{int(duration // 60):02d}"
        seconds = f"{int(duration % 60):02d}"
        elapsed = f"{minutes}:{seconds}"

        if duration > 0:
            speed = (n + 1) / duration
            time_left = iters_left / speed
            tl_minutes = f"{int(time_left // 60):02d}"
            tl_seconds = f"{int(time_left % 60):02d}"
            time_left = f"{tl_minutes}:{tl_seconds}"
        else:
            speed = 0
            time_left = "00:00"

        data_to_display = (
            f"{percent}%|| {n + 1}/{max} "
            f"[{elapsed}<{time_left}, {speed:.2f}it/s]"
        )

        data_len = len(data_to_display)
        progress_bar = get_progress_bar(n, max, data_len)

        print(
            f"\r\033[K{data_to_display.replace('||', progress_bar)}",
            end="", flush=True)

        yield n
