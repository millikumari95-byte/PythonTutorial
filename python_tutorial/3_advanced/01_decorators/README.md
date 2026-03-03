# Advanced: Decorators

## Explanation
Decorators are a powerful way to modify or extend the behavior of functions or methods without permanently modifying their code. They are essentially functions that take another function as an argument and return a new function.

The `@` syntax is "syntactic sugar" for `func = decorator(func)`.

## Interview Questions
1. **What is a decorator in Python?**
   - A function that wraps another function to add functionality.
2. **What does `@functools.wraps` do?**
   - It preserves the metadata (like the function name and docstrings) of the original function.
3. **How do you pass arguments to a decorator?**
   - You need another layer of nesting (a decorator factory).
