# 04: Loops (For and While)

## Explanation
- **for**: Iterates over a sequence (list, range, string).
- **while**: Repeats as long as a condition is True.
- **break**: Stops the loop immediately.
- **continue**: Skips the current iteration and goes to the next.
- **for-else**: An optional block that runs *only if* the loop completes naturally (without hitting a `break`).

## For-Else Construct Explained
It's often confusing for beginners because it feels like an `if-else`. A better name would have been "if no break". Use it when you are searching for something and want to perform an action only if the search *fails* (i.e., you never broke out of the loop).

```python
# Searching for a number
for x in range(2, 30, 2):
    if x == 15: # Not possible in this range, but as an example:
        print("Found 15!")
        break
else:
    print("15 was not found in the list of even numbers.")
```

## Interview Questions
1. **What is the `range()` function?**
   - It generates a sequence of numbers (start, stop, step).
2. **When would you use a `while` loop over a `for` loop?**
   - When the number of iterations isn't known beforehand and depends on a condition.
3. **What is the `else` clause in a for loop used for?**
   - It executes if the loop finishes normally without being terminated by a `break` statement.
3. **What is an infinite loop and how do you stop it?**
   - A loop that never meets its end condition (e.g., `while True`). Stop it with `Ctrl+C`.
