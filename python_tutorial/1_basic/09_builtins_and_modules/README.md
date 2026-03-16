# 09: Built-in Functions and Modules

## Explanation
Python comes with a set of functions and modules already available for use.

### Built-in Functions
These are functions that are always available without needing to import anything.
- `print()`: Outputs text or variables to the console.
- `input()`: Allows you to receive input from the user.
- `len()`: Length of strings, lists, etc.
- `max()` / `min()`: Find the highest/lowest values.
- `type()`: Check the data type of a variable.

### Built-in Modules
Python’s "batteries included" philosophy means it has a standard library of modules you can `import`.
- `math`: For advanced math operations (`sqrt`, `sin`, `cos`).
- `random`: For generating random numbers.
- `os`: For interacting with the operating system.

## Interview Questions
1. **What is the difference between a built-in function and a module?**
   - Built-in functions are always available (e.g., `print()`), while modules must be explicitly imported using the `import` keyword (e.g., `import math`).
2. **How do you list all functions available in a module?**
   - Use the `dir()` function, for example: `dir(math)`.
3. **What is the `import` keyword used for?**
   - It is used to bring code from external modules or libraries into the current script's namespace.
