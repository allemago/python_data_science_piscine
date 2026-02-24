#!/usr/bin/env python3

from load_image import ft_load


print("\033[1;32mJPG:\033[0m")
print(ft_load("landape.jpg"))

print("\n\033[1;32mPNG:\033[0m")
print(ft_load("pikachu.png"))

print("\n\033[1;32mWEBP:\033[0m")
print(ft_load("village.webp"))
