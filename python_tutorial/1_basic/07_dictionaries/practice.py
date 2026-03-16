"""
Topic: Dictionaries
Collections of key-value pairs.
"""

# Exercise 1: Safe Access
# Return the value for 'key' in 'd'. If 'key' is missing, return "Not Found".
# Use the .get() method.
def safe_get(d, key):
    pass

# Exercise 2: Adding and Updating
# Add key 'c' with value 3 and update key 'a' to 10 in dictionary 'd'.
def update_dict(d):
    pass

# Exercise 3: Iteration
# Return a list of all values in the dictionary 'd'.
def get_all_values(d):
    pass

if __name__ == "__main__":
    # Test Exercise 1
    my_dict = {"a": 1, "b": 2}
    assert safe_get(my_dict, "a") == 1
    assert safe_get(my_dict, "c") == "Not Found"
    print("Exercise 1: Success!")

    # Test Exercise 2
    d = {"a": 1, "b": 2}
    update_dict(d)
    assert d["c"] == 3
    assert d["a"] == 10
    print("Exercise 2: Success!")

    # Test Exercise 3
    assert sorted(get_all_values({"x": 10, "y": 20})) == [10, 20]
    print("Exercise 3: Success!")
