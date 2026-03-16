"""
Topic: Control Flow
Using if, elif, and else to control program execution.
"""

# Exercise 1: Grade Categorization
# Return 'A' for score >= 90, 'B' for score >= 80, 'C' for score >= 70, else 'F'.
def get_grade(score):
    pass

# Exercise 2: Truthiness
# Return "Empty" if the list 'items' is empty, else "Not Empty".
# Use the truthiness of the list.
def check_list_empty(items):
    pass

# Exercise 3: Even or Odd
# Return "Even" if 'num' is even, else "Odd".
def even_or_odd(num):
    pass

if __name__ == "__main__":
    # Test Exercise 1
    assert get_grade(95) == 'A'
    assert get_grade(82) == 'B'
    assert get_grade(60) == 'F'
    print("Exercise 1: Success!")

    # Test Exercise 2
    assert check_list_empty([]) == "Empty"
    assert check_list_empty([1, 2]) == "Not Empty"
    print("Exercise 2: Success!")

    # Test Exercise 3
    assert even_or_odd(10) == "Even"
    assert even_or_odd(7) == "Odd"
    print("Exercise 3: Success!")
