#!/usr/bin/env python3.10

ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}

ft_list[1] = "World!"
ft_tuple = ("Hello", "France!")
ft_set.symmetric_difference_update({"Paris!", "tutu!"})
ft_dict.update({"Hello": "42Paris!"})

print(f"list = {ft_list}")
print(f"tuple = {ft_tuple}")
print(f"set = {ft_set}")
print(f"dict = {ft_dict}")
