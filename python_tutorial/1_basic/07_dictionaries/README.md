# 07: Dictionaries

## Explanation
Dictionaries are unordered (Python 3.7+ preserves insertion order), mutable collections of key-value pairs. Keys must be unique and immutable (like strings or numbers).

## Interview Questions
1. **How do you handle a missing key in a dictionary?**
   - Use the `.get()` method (returns `None` or a default value) instead of `[]` to avoid a `KeyError`.
2. **Can a list be a dictionary key?**
   - No, because lists are mutable (not hashable).
3. **What is the difference between `pop()` and `del`?**
   - `pop()` removes and returns the value of a specific key. `del` just removes the key.
