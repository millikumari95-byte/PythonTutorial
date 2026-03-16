"""
Topic: Inheritance and Polymorphism
Creating subclasses and overriding methods.
"""

# Exercise 1: Basic Inheritance
# Create a 'Vehicle' class with 'brand' and a 'start' method.
# Create a 'Car' subclass that inherits from 'Vehicle'.
class Vehicle:
    pass

class Car(Vehicle):
    pass

# Exercise 2: Using super()
# Create a 'Rectangle' class with 'width' and 'height'.
# Create a 'Square' subclass that uses super() to initialize 'width' and 'height'.
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

class Square(Rectangle):
    def __init__(self, side):
        pass

# Exercise 3: Polymorphism
# Create 'Cat' and 'Dog' classes with a 'speak' method returning "Meow" and "Woof".
# Write a function that takes an animal and returns its 'speak()' result.
def animal_sound(animal):
    pass

class Cat:
    pass

class Dog:
    pass

if __name__ == "__main__":
    # Test Exercise 1
    my_car = Car("Toyota")
    assert my_car.brand == "Toyota"
    print("Exercise 1: Success!")

    # Test Exercise 2
    sq = Square(5)
    assert sq.width == 5 and sq.height == 5
    print("Exercise 2: Success!")

    # Test Exercise 3
    assert animal_sound(Cat()) == "Meow"
    assert animal_sound(Dog()) == "Woof"
    print("Exercise 3: Success!")
