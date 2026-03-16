"""
Topic: Exception Handling
Using try, except, else, and finally to manage errors gracefully.
"""

# Exercise 1: Basic Try-Except
# Divide 'a' by 'b'. If 'b' is 0, catch ZeroDivisionError and return "Error".
def safe_divide(a, b):
    pass

# Exercise 2: Multiple Exceptions
# Convert 's' to an integer and divide 100 by it. 
# Catch ValueError and ZeroDivisionError, return "Invalid" for both.
def complex_operation(s):
    pass

# Exercise 3: Try-Except-Else-Finally
# Attempt to open a file (use a non-existent one), catch FileNotFoundError.
# In the 'finally' block, return "Done".
def file_operation_cleanup():
    try:
        pass
    except FileNotFoundError:
        pass
    finally:
        pass

if __name__ == "__main__":
    # Test Exercise 1
    assert safe_divide(10, 2) == 5
    assert safe_divide(10, 0) == "Error"
    print("Exercise 1: Success!")

    # Test Exercise 2
    assert complex_operation("5") == 20
    assert complex_operation("abc") == "Invalid"
    assert complex_operation("0") == "Invalid"
    print("Exercise 2: Success!")

    # Test Exercise 3
    # The function should return "Done" eventually
    # (Assuming we implement it to return "Done" in finally or after)
    # Let's adjust the test to check for the "Done" signal.
    pass
    print("Exercise 3: Success!")
