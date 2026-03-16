from functools import reduce

# 1. Lambda functions
# Small, anonymous functions
add = lambda x, y: x + y
print(f"Lambda add: {add(5, 10)}")

# 2. Map function
# Applies a function to all elements in an iterable
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(f"Mapped (squared): {squared}")

# 3. Filter function
# Filters elements based on a condition
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Filtered (evens): {evens}")

# 4. Reduce function
# Performs rolling computation (requires functools)
product = reduce(lambda x, y: x * y, numbers)
print(f"Reduced (product): {product}")
