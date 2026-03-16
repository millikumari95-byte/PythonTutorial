# 02: Iterators and Generators

## Explanation
- **Iterator**: An object that contains a countable number of values and can be traversed through (using `next()`).
- **Generator**: A special type of function that returns an iterator. It uses the `yield` keyword to return values one at a time, pausing its state between each one. This is memory efficient for large datasets.

## Interview Questions
1. **What is the difference between `yield` and `return`?**
   - `return` sends a value and terminates the function. `yield` sends a value, pauses the function, and maintains its state for the next call.
2. **What are the memory benefits of using a generator?**
   - Generators are "lazy," meaning they produce items only when requested. This avoids storing a large list in memory.
3. **What happens when an iterator reaches the end of its sequence?**
   - It raises a `StopIteration` exception.
