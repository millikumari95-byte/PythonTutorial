"""
Topic: Functions
Defining functions, using arguments, and return vs print.
"""

# Exercise 1: Max of Three
# Return the maximum of a, b, and c.
def max_of_three(a, b, c):
    pass

# Exercise 2: Default Arguments
# Create a function 'greet' that takes 'name' and 'greeting' (default "Hello").
# It should return "{greeting}, {name}!".
def greet(name, greeting="Hello"):
    pass

# Exercise 3: Variable Arguments (*args)
# Create a function 'sum_all' that takes any number of arguments and returns their sum.
def sum_all(*args):
    pass

if __name__ == "__main__":
    # Test Exercise 1
    assert max_of_three(10, 20, 15) == 20
    print("Exercise 1: Success!")

    # Test Exercise 2
    assert greet("Alice") == "Hello, Alice!"
    assert greet("Bob", "Hi") == "Hi, Bob!"
    print("Exercise 2: Success!")

    # Test Exercise 3
    assert sum_all(1, 2, 3, 4) == 10
    assert sum_all(10, 20) == 30
    print("Exercise 3: Success!")
