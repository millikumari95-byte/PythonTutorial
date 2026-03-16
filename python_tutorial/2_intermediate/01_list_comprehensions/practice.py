"""
Topic: List Comprehensions
A concise way to create lists using the [expression for item in iterable if condition] syntax.
"""

# Exercise 1: Basic Comprehension
# Create a list of squares for numbers from 1 to 10 (inclusive).
def get_squares():
    pass

# Exercise 2: Conditional Comprehension
# Given a list of numbers, return a new list containing only those divisible by 3.
def divisible_by_three(nums):
    pass

# Exercise 3: Nested Comprehension
# Create a list of tuples (x, y) where x is from [1, 2] and y is from ['a', 'b'].
def get_combinations():
    pass

if __name__ == "__main__":
    # Test Exercise 1
    assert get_squares() == [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
    print("Exercise 1: Success!")

    # Test Exercise 2
    assert divisible_by_three([1, 3, 4, 6, 8, 9]) == [3, 6, 9]
    print("Exercise 2: Success!")

    # Test Exercise 3
    assert get_combinations() == [(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b')]
    print("Exercise 3: Success!")
