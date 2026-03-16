# 09: Logging

## Explanation
The `logging` module is used for tracking events that happen while a program is running. It is better than using `print()` for debugging and monitoring production applications.
- **Log Levels**:
  - `DEBUG`: Detailed information (for diagnosing problems).
  - `INFO`: Confirmation that things are working as expected.
  - `WARNING`: An indication of something unexpected.
  - `ERROR`: A more serious problem.
  - `CRITICAL`: A very serious error.

## Interview Questions
1. **Why is it better to use `logging` than `print()` statements?**
   - Logging offers level-based filtering, timestamping, and the ability to send logs to files or remote servers without changing the code.
2. **What is the default logging level?**
   - The default level is `WARNING`.
3. **How do you change the format of log messages?**
   - Using the `format` parameter in `logging.basicConfig()`.
