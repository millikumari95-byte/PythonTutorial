"""
Topic: Regular Expressions
Pattern matching and string manipulation using the 're' module.
"""
import re

# Exercise 1: Finding Patterns
# Return True if 'text' contains any digits, else False.
def has_digits(text):
    pass

# Exercise 2: Extracting Data
# Use re.findall to extract all words starting with 'p' in 'text'.
def find_p_words(text):
    pass

# Exercise 3: Replacing Text
# Replace all whitespaces in 'text' with a hyphen '-'.
def hyphenate(text):
    pass

if __name__ == "__main__":
    # Test Exercise 1
    assert has_digits("User123") == True
    assert has_digits("User") == False
    print("Exercise 1: Success!")

    # Test Exercise 2
    assert find_p_words("python is a powerful programming language") == ["python", "powerful", "programming"]
    print("Exercise 2: Success!")

    # Test Exercise 3
    assert hyphenate("Hello World Python") == "Hello-World-Python"
    print("Exercise 3: Success!")
