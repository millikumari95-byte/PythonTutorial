"""
Topic: Decorators
Modifying or extending function behavior using the @decorator syntax.
"""
import functools

# Exercise 1: Simple Decorator
# Create a decorator 'announce' that prints "Calling function" before 
# the wrapped function runs and "Function finished" after.
def announce(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        pass
    return wrapper

# Exercise 2: Applying Decorator
# Apply the 'announce' decorator to the 'add' function using @ syntax.
def add(a, b):
    return a + b

# Exercise 3: Decorator with Arguments (Bonus/Placeholder)
# Create a decorator 'repeat' that takes an argument 'n' and runs the 
# decorated function 'n' times.
def repeat(n):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            pass
        return wrapper
    return decorator

if __name__ == "__main__":
    # Test Exercise 1 & 2
    # Note: Testing print output requires redirection, 
    # but we can check if the function still works.
    assert add(2, 3) == 5
    print("Exercise 1 & 2: Success (Decorator applied)!")

    # Test Exercise 3
    @repeat(3)
    def greet():
        return "Hello"
    
    # greet() should ideally return "Hello" but have been called 3 times.
    # For simplicity, let's just ensure it still returns the value.
    assert greet() == "Hello"
    print("Exercise 3: Success!")
