"""
Topic: Operators
Arithmetic, Comparison, and Logical operators are used to perform operations on values.
"""

# Exercise 1: Modulus and Floor Division
# Return the remainder of 'a' divided by 'b' and the result of floor division.
def division_operations(a, b):
    remainder = None
    floor_div = None
    return remainder, floor_div

# Exercise 2: Comparison
# Check if 'x' is greater than 10 and less than or equal to 20.
def is_in_range(x):
    pass

# Exercise 3: Logical Operators
# Use 'not' and 'or' to return True if 'is_raining' is False or 'has_umbrella' is True.
def logical_check(is_raining, has_umbrella):
    pass

if __name__ == "__main__":
    # Test Exercise 1
    assert division_operations(10, 3) == (1, 3)
    print("Exercise 1: Success!")

    # Test Exercise 2
    assert is_in_range(15) == True
    assert is_in_range(25) == False
    print("Exercise 2: Success!")

    # Test Exercise 3
    assert logical_check(False, False) == True
    assert logical_check(True, True) == True
    print("Exercise 3: Success!")
