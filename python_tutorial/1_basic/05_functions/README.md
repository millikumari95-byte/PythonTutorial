# 05: Functions

## Explanation
Functions are blocks of code that run when called. They allow for code reuse, modularity, and better organization.

### 1. Built-in Functions
These are functions provided by Python (e.g., `print()`, `input()`, `len()`, `min()`, `max()`).

### 2. User-Defined Functions
You can create your own functions using the `def` keyword.
- **Syntax**: `def function_name(parameters):`
- **Arguments**: Values you pass into a function.
- **Calling**: Using the function name followed by parentheses: `function_name()`.

### 3. Return vs. Print (Key Concept)
- **`print()`**: Simply displays a value on the screen. The value cannot be used for further calculations.
- **`return`**: Sends a value back to the caller. This allows you to store the result in a variable and use it later.

### 4. Type Checking in Functions
Since Python is dynamically typed, it's good practice to check if the arguments passed are of the expected type to avoid errors during operations like addition.

## Interview Questions
1. **What is the difference between `print()` and `return` inside a function?**
   - `print()` outputs to the console; `return` gives a value back to the code that called it.
2. **What are default arguments?**
   - Arguments that take a predefined value if no input is provided during the call.
3. **What is the purpose of the `def` keyword?**
   - It is used to define or declare a new user-defined function.
4. **What are `*args` and `**kwargs`?**
   - `*args` passes a variable-length list of positional arguments; `**kwargs` passes a variable-length list of keyword arguments.
