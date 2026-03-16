"""
Topic: Iterators and Generators
Memory-efficient ways to handle sequences of data using 'next()' and 'yield'.
"""

# Exercise 1: Iterator Basics
# Convert 'nums' into an iterator and use next() to get the first two elements.
def get_first_two(nums):
    it = iter(nums)
    first = None
    second = None
    return first, second

# Exercise 2: Simple Generator
# Create a generator function 'even_gen' that yields even numbers up to 'n' (inclusive).
def even_gen(n):
    pass

# Exercise 3: Memory Efficiency
# Write a generator 'fibonacci' that yields the Fibonacci sequence up to 'n' terms.
def fibonacci(n):
    pass

if __name__ == "__main__":
    # Test Exercise 1
    assert get_first_two([10, 20, 30]) == (10, 20)
    print("Exercise 1: Success!")

    # Test Exercise 2
    assert list(even_gen(10)) == [0, 2, 4, 6, 8, 10]
    print("Exercise 2: Success!")

    # Test Exercise 3
    assert list(fibonacci(5)) == [0, 1, 1, 2, 3]
    print("Exercise 3: Success!")
