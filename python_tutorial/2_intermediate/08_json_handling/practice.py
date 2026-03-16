"""
Topic: JSON Handling
Converting between Python objects and JSON format.
"""
import json

# Exercise 1: Serialization
# Convert the dictionary 'data' into a JSON-formatted string.
def to_json(data):
    pass

# Exercise 2: Deserialization
# Convert the JSON string 'json_str' back into a Python dictionary.
def from_json(json_str):
    pass

# Exercise 3: File Operations
# Write 'data' to 'data.json' and then read it back.
def json_file_ops(data, filename):
    pass

if __name__ == "__main__":
    data = {"name": "Alice", "age": 25, "city": "New York"}
    
    # Test Exercise 1
    js = to_json(data)
    assert isinstance(js, str)
    assert '"name": "Alice"' in js
    print("Exercise 1: Success!")

    # Test Exercise 2
    assert from_json(js) == data
    print("Exercise 2: Success!")

    # Test Exercise 3
    filename = "data.json"
    assert json_file_ops(data, filename) == data
    print("Exercise 3: Success!")
    
    import os
    if os.path.exists(filename):
        os.remove(filename)
