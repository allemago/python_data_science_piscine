#!/usr/bin/env python3.10

from time import sleep
from tqdm import tqdm
from Loading import ft_tqdm

print("-> My ft_tqdm\n")
for elem in ft_tqdm(range(333)):
    sleep(0.005)
print()

print("\n------\n")

print("-> Original tqdm\n")
for elem in tqdm(range(333)):
    sleep(0.005)
print()
