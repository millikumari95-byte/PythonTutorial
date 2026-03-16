# 00: Functional Programming

## Explanation
Functional programming treats computation as the evaluation of mathematical functions and avoids changing state and mutable data.

- **Lambda**: Small, anonymous functions.
- **Map**: Applies a function to all items in an input list.
- **Filter**: Creates a list of elements for which a function returns true.
- **Reduce**: Performs a rolling computation to sequential pairs of values in a list (from `functools`).

## Interview Questions
1. **What is a "pure function"?**
   - A function where the output value is determined only by its input values, without observable side effects.
2. **When should you use `map` instead of a loop?**
   - When performing a simple transformation on all elements of an iterable.
3. **What does the `filter` function do?**
   - It filters an iterable based on a boolean function.
