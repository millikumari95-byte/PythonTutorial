"""
Topic: Built-in Functions and Modules
Using Python's built-in capabilities and the standard library.
"""
import math
import random

# Exercise 1: Math Module
# Return the square root of 'x' using the math module.
def get_sqrt(x):
    pass

# Exercise 2: Random Module
# Return a random integer between 'a' and 'b' (inclusive).
def get_random_int(a, b):
    pass

# Exercise 3: Built-in Functions
# Return the maximum value in the list 'nums'.
def find_max(nums):
    pass

if __name__ == "__main__":
    # Test Exercise 1
    assert get_sqrt(144) == 12.0
    print("Exercise 1: Success!")

    # Test Exercise 2
    val = get_random_int(1, 10)
    assert 1 <= val <= 10
    print("Exercise 2: Success!")

    # Test Exercise 3
    assert find_max([1, 5, 3, 9, 2]) == 9
    print("Exercise 3: Success!")
