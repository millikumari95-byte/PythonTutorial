# String basics
msg = "  Python is fun!  "

# Methods
print(f"Lower: '{msg.lower()}'")
print(f"Upper: '{msg.upper()}'")
print(f"Strip (trim): '{msg.strip()}'")
print(f"Replace: '{msg.replace('fun', 'great')}'")
print(f"Split: {msg.split()}")  # Returns a list

# Formatting
name = "Alice"
age = 30
print(f"F-String: {name} is {age}")
print("Format method: {} is {}".format(name, age))
