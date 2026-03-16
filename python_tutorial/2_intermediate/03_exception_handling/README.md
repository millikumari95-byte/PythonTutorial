# 03: Exception Handling

## Explanation
Python uses `try`, `except`, `else`, and `finally` to handle errors (exceptions).
- `try`: Code that might raise an error.
- `except`: Code to run if an error occurs.
- `else`: Code to run if no error occurs in the `try` block.
- `finally`: Code that always runs, regardless of an error.

## Interview Questions
1. **What is the difference between `Exception` and `BaseException`?**
   - `BaseException` is the root class for all exceptions. `Exception` is the base class for all non-exit exceptions (the ones you should usually catch).
2. **What does the `finally` block do?**
   - It executes code after the `try` and `except` blocks, regardless of whether an exception was raised.
3. **Can you catch multiple exceptions in one block?**
   - Yes, using a tuple: `except (ValueError, ZeroDivisionError):`.
