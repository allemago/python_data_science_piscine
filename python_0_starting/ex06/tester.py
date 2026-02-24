#!/usr/bin/env python3.10

from ft_filter import ft_filter


def is_even(x):
    return x % 2 == 0


# Test 1 - keep even numbers
data = [1, 2, 3, 4, 5, 6]
result = ft_filter(is_even, data)
print(
    f"TEST 1 :\nft_filter -> {list(result)}\n"
    f"filter -> {list(filter(is_even, data))}\n")


# Test 2 - keep only truthy values
data = [0, 1, "", "abc", [], [1], None, False, True]
result = ft_filter(None, data)
print(
    f"TEST 2 :\nft_filter -> {list(result)}\n"
    f"filter -> {list(filter(None, data))}\n")


# Test 3 - verify it works with an iterator
data1 = iter([1, 2, 3, 4])
data2 = iter([1, 2, 3, 4])
result = ft_filter(lambda x: x > 2, data1)
print(
    f"TEST 3 :\nft_filter -> {list(result)}\n"
    f"filter -> {list(filter(lambda x: x > 2, data2))}\n")


# Test 4 - should return an empty list
data = []
result = ft_filter(lambda x: x > 0, data)
print(
    f"TEST 4 :\nft_filter -> {list(result)}\n"
    f"filter -> {list(filter(lambda x: x > 0, data))}\n")


# Test 5 - must raise TypeError (both paramaters are None)
try:
    ft_filter(None, None)
except TypeError as e:
    print(f"TEST 5 :\nft_filter -> TypeError: {e}")
try:
    filter(None, None)
except TypeError as e:
    print(f"filter -> TypeError: {e}\n")

# Test 6 - DOCSTRING
print(
    f"TEST 6 : \nft_filter -> {ft_filter.__doc__}\n"
    f"filter ->\n{filter.__doc__}")
