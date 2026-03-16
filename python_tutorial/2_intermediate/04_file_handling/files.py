# Writing to a file
with open("test.txt", "w") as f:
    f.write("Hello, Python File Handling!
")
    f.write("This is a second line.")

# Reading from a file
with open("test.txt", "r") as f:
    content = f.read()
    print("Full file content:")
    print(content)

# Reading line by line
with open("test.txt", "r") as f:
    print("
Reading line by line:")
    for line in f:
        print(line.strip())

# Appending
with open("test.txt", "a") as f:
    f.write("
Adding a new line at the end.")
