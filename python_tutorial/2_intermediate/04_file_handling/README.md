# 04: File Handling

## Explanation
Python allows you to read from and write to files using the `open()` function.
- **Modes**:
  - `r`: Read (default).
  - `w`: Write (overwrites).
  - `a`: Append (adds to end).
  - `b`: Binary mode (for images, etc.).

The `with` statement (context manager) is the best practice for opening files as it automatically closes the file for you.

## Interview Questions
1. **Why is it better to use the `with` statement for file operations?**
   - It ensures the file is closed automatically even if an exception occurs.
2. **What is the difference between `read()`, `readline()`, and `readlines()`?**
   - `read()`: Reads the whole file.
   - `readline()`: Reads one line at a time.
   - `readlines()`: Reads all lines into a list.
3. **How do you handle binary files?**
   - By appending `b` to the mode, like `rb` or `wb`.
