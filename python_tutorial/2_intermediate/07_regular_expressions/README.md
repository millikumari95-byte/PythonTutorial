# 07: Regular Expressions (Regex)

## Explanation
Regular Expressions are powerful tools for pattern matching and string manipulation. They are part of the `re` module.
- `\d`: Matches any digit.
- `\w`: Matches any alphanumeric character.
- `\s`: Matches any whitespace.
- `*`: Matches zero or more occurrences.
- `+`: Matches one or more occurrences.

## Interview Questions
1. **What is the difference between `re.match()` and `re.search()`?**
   - `re.match()` only searches at the beginning of a string, while `re.search()` searches the entire string.
2. **How do you find all occurrences of a pattern in a string?**
   - Using the `re.findall()` method.
3. **What does the `r` prefix mean in a regex string (e.g., `r"\d"`)?**
   - It denotes a "raw" string, ensuring that backslashes are not treated as escape characters.
