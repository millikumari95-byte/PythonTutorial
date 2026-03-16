# Basic Try-Except
try:
    num = int(input("Enter a number: "))
    result = 10 / num
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError:
    print("Invalid input! Please enter a number.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    print("Execution complete.")

# Raising custom exceptions
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    print(f"Age is: {age}")

try:
    check_age(-5)
except ValueError as ve:
    print(f"Error caught: {ve}")
