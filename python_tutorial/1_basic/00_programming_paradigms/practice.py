"""
Topic: Programming Paradigms
Python supports multiple paradigms: Procedural, Functional, and Object-Oriented.
"""

# Exercise 1: Procedural Programming
# Write a function 'calculate_area' that takes width and height and returns the area.
def calculate_area(width, height):
    pass

# Exercise 2: Functional Programming
# Create a lambda function 'square' that takes a number and returns its square.
square = None

# Exercise 3: Object-Oriented Programming
# Create a class 'Dog' with an '__init__' method that sets the 'name' attribute
# and a 'bark' method that returns "Woof!".
class Dog:
    pass

if __name__ == "__main__":
    # Test Exercise 1
    assert calculate_area(5, 10) == 50
    print("Exercise 1: Success!")

    # Test Exercise 2
    assert square(4) == 16
    print("Exercise 2: Success!")

    # Test Exercise 3
    my_dog = Dog("Buddy")
    assert my_dog.name == "Buddy"
    assert my_dog.bark() == "Woof!"
    print("Exercise 3: Success!")
