"""
Topic: Functional Programming
Using lambda, map, filter, and reduce for functional style programming.
"""
from functools import reduce

# Exercise 1: Map
# Use 'map' and a lambda function to double each number in 'nums'.
def double_numbers(nums):
    pass

# Exercise 2: Filter
# Use 'filter' and a lambda function to return only the odd numbers from 'nums'.
def filter_odds(nums):
    pass

# Exercise 3: Reduce
# Use 'reduce' and a lambda function to find the product of all numbers in 'nums'.
def product_all(nums):
    pass

if __name__ == "__main__":
    nums = [1, 2, 3, 4, 5]
    
    # Test Exercise 1
    assert list(double_numbers(nums)) == [2, 4, 6, 8, 10]
    print("Exercise 1: Success!")

    # Test Exercise 2
    assert list(filter_odds(nums)) == [1, 3, 5]
    print("Exercise 2: Success!")

    # Test Exercise 3
    assert product_all(nums) == 120
    print("Exercise 3: Success!")
