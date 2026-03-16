import logging

# Basic configuration
logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

# Log messages at different levels
logging.debug("This is a debug message.")
logging.info("This is an informational message.")
logging.warning("This is a warning message!")
logging.error("This is an error message!")
logging.critical("This is a critical message!")

# Logging to a file (optional configuration)
# logging.basicConfig(filename='app.log', level=logging.INFO)
