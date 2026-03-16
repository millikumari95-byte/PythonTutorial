"""
Topic: Loops
For and While loops, and the unique for-else construct.
"""

# Exercise 1: Summing with Range
# Use a for loop and range() to return the sum of numbers from 1 to 'n' (inclusive).
def sum_to_n(n):
    pass

# Exercise 2: While Loop
# Use a while loop to find the smallest power of 2 that is greater than 'threshold'.
def power_of_two_greater_than(threshold):
    pass

# Exercise 3: For-Else
# Search for 'target' in 'numbers'. If found, return the index. 
# If NOT found (use 'else' block), return -1.
def find_target(numbers, target):
    pass

if __name__ == "__main__":
    # Test Exercise 1
    assert sum_to_n(10) == 55
    print("Exercise 1: Success!")

    # Test Exercise 2
    assert power_of_two_greater_than(100) == 128
    print("Exercise 2: Success!")

    # Test Exercise 3
    assert find_target([1, 3, 5, 7], 5) == 2
    assert find_target([1, 3, 5, 7], 4) == -1
    print("Exercise 3: Success!")
