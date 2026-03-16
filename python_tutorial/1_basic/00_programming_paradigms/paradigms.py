# 1. Procedural Programming
# Focuses on functions/procedures
def calculate_area(length, width):
    return length * width

l, w = 10, 5
area = calculate_area(l, w)
print(f"Procedural Area: {area}")

# 2. Functional Programming
# Focuses on pure functions, immutability, and higher-order functions
numbers = [1, 2, 3, 4, 5]
# Using lambda and map (functional approach)
squared_numbers = list(map(lambda x: x**2, numbers))
print(f"Functional Squared Numbers: {squared_numbers}")

# 3. Object-Oriented Programming (OOP)
# Focuses on objects (data + behavior)
class Rectangle:
    def __init__(self, length, width):
        self.length = length  # Attribute
        self.width = width    # Attribute

    def get_area(self):  # Method (Behavior)
        return self.length * self.width

rect = Rectangle(10, 5)  # Object (Instance of Class)
print(f"OOP Area: {rect.get_area()}")
