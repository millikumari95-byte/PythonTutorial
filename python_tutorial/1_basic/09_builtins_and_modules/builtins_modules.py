# Built-in Functions
# ------------------

# len(): Returns the length (number of items) of an object
text = "hello"
print(f"Length of '{text}': {len(text)}")

# pow(): Returns x to the power of y
base, exp = 2, 10
print(f"{base} to the power of {exp}: {pow(base, exp)}")

# max() and min(): Returns the largest/smallest item in an iterable
numbers = (1, 2, 3, 4, 5, 6, 7, 8)
print(f"Max in {numbers}: {max(numbers)}")
print(f"Min in {numbers}: {min(numbers)}")

# Built-in Modules
# ----------------

# The 'math' module provides access to mathematical functions
import math
number = 100
print(f"Square root of {number}: {math.sqrt(number)}")

# The 'random' module (common for basics)
import random
print(f"Random number between 1 and 10: {random.randint(1, 10)}")
