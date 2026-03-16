# 08: JSON Handling

## Explanation
JSON (JavaScript Object Notation) is a lightweight data format commonly used for data exchange between a client and a server. Python's `json` module makes it easy to work with JSON data.
- **Serialization**: Converting a Python object into a JSON string (`dumps()`) or writing it to a file (`dump()`).
- **Deserialization**: Converting a JSON string back into a Python object (`loads()`) or reading it from a file (`load()`).

## Interview Questions
1. **What is the difference between `json.dump()` and `json.dumps()`?**
   - `json.dump()` writes JSON data directly to a file-like object, while `json.dumps()` returns a JSON-formatted string.
2. **How does Python handle JSON data types?**
   - Python objects (like dicts and lists) are automatically mapped to JSON objects and arrays.
3. **What is the `indent` parameter in `json.dumps()` used for?**
   - It is used to format the JSON string with indentation for better readability (pretty printing).
