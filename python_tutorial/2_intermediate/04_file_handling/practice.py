"""
Topic: File Handling
Reading from and writing to files using the 'with' statement.
"""
import os

# Exercise 1: Writing to a File
# Write the string 'content' to a file named 'practice.txt'.
def write_file(content):
    pass

# Exercise 2: Reading from a File
# Read and return the entire content of 'practice.txt'.
def read_file():
    pass

# Exercise 3: Appending to a File
# Append the string 'new_line' to 'practice.txt' on a new line.
def append_to_file(new_line):
    pass

if __name__ == "__main__":
    filename = "practice.txt"
    
    # Test Exercise 1
    write_file("Hello World")
    assert os.path.exists(filename)
    print("Exercise 1: Success!")

    # Test Exercise 2
    assert read_file() == "Hello World"
    print("Exercise 2: Success!")

    # Test Exercise 3
    append_to_file("Python is fun")
    content = read_file()
    assert "Python is fun" in content
    print("Exercise 3: Success!")
    
    # Cleanup
    if os.path.exists(filename):
        os.remove(filename)
