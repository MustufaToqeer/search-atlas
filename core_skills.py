# from random import random
from random import randint

# Initialise list of random integers
rand_list = []
for i in range(10):
    rand_list.append(randint(1, 20))
print(rand_list)

# List of integers less 10 using list comprehension
list_comprehension_below_10 = [number for number in rand_list if number < 10]
print(list_comprehension_below_10)

# List of integers less than 10 using filter function
list_comprehension_below_10_filter = list(filter(lambda number: number < 10, rand_list))
print(list_comprehension_below_10_filter)
