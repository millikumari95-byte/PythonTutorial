# Defining and calling a basic function
def say_hello(name="Guest"):
    return f"Hello, {name}!"

print(say_hello("John"))
print(say_hello())  # Uses default value

# Function with multiple arguments
def add_numbers(a, b):
    return a + b

result = add_numbers(10, 20)
print(f"Result: {result}")

# Arbitrary arguments (*args)
def sum_all(*numbers):
    return sum(numbers)

print(f"Sum of 1, 2, 3: {sum_all(1, 2, 3)}")
