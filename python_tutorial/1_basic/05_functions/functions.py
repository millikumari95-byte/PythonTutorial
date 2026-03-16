#def nameoffunction(arg1,arg2,arg3,...):
   #  print("")


# 1. Built-in Functions
# Already provided by Python
print("Hello, World!")  # Output to console
name = "Gemini"
print(f"Length of '{name}': {len(name)}")
print(f"Minimum of 10, 5, 20: {min(10, 5, 20)}")

# 2. User-Defined Functions
# Define using 'def', then call by name

# Basic version with print()
def sum_simple(arg1, arg2):
    print(f"Simple sum result: {arg1 + arg2}")

sum_simple(15, 60)
sum_simple('hello', 'world')

# Version with type checking
def sum_safe_print(arg1, arg2):
    if type(arg1) != type(arg2):
        print("Error: please give arguments of the same type.")
        return
    print(f"Safe print result: {arg1 + arg2}")

sum_safe_print(15, 'world')  # Should print error

# 3. Return vs. Print (Best Practice)
# Using 'return' allows you to store the result in a variable
def sum_final(arg1, arg2):
    if type(arg1) != type(arg2):
        print("Error: please give arguments of the same type.")
        return None
    return arg1 + arg2

# Storing the result for further use
total = sum_final(15, 60)
if total is not None:
    print(f"The result of return: {total}")
    # We can perform more math with the 'return' value:
    print(f"Total squared: {total ** 2}")

# 4. Arbitrary arguments (*args)
def sum_all(*numbers):
    return sum(numbers)

print(f"Sum of 1, 2, 3: {sum_all(1, 2, 3)}")
