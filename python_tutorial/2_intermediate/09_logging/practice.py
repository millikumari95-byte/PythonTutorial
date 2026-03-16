"""
Topic: Logging
Tracking events and debugging using the 'logging' module.
"""
import logging
import io

# Exercise 1: Basic Configuration
# Configure logging to write to an in-memory stream (StringIO) and return the stream.
# Set the level to INFO.
def setup_logging():
    log_stream = io.StringIO()
    # Your code here: logging.basicConfig(...)
    return log_stream

# Exercise 2: Logging Messages
# Log an INFO message "System start" and a WARNING message "Low disk space".
def log_messages():
    pass

# Exercise 3: Custom Format
# (Theoretical/Placeholder) Return a logging format string that includes 
# %(levelname)s and %(message)s.
def get_format_string():
    pass

if __name__ == "__main__":
    # Test setup might be tricky with basicConfig as it's global, 
    # but we can verify the concepts.
    fmt = get_format_string()
    assert "%(levelname)s" in fmt
    assert "%(message)s" in fmt
    print("Exercise 3: Success!")
    
    # Note: Full validation of logging output usually requires 
    # resetting the logger or using sophisticated test fixtures.
    print("Logging exercises prepared.")
