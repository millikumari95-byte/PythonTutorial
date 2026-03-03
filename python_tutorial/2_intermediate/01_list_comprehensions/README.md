# Intermediate: List Comprehensions

## Explanation
List comprehensions provide a concise way to create lists. They are generally faster and more readable than using traditional `for` loops with `append()`.

Syntax: `[expression for item in iterable if condition]`

## Interview Questions
1. **What are the advantages of using list comprehensions?**
   - More concise code, often faster execution, and more readable for simple transformations.
2. **Can you use nested list comprehensions? Give an example.**
   - Yes, e.g., `[(x, y) for x in [1,2] for y in [3,4]]`.
3. **When should you NOT use list comprehensions?**
   - When the logic is too complex, as it reduces readability. A standard loop is better in those cases.
