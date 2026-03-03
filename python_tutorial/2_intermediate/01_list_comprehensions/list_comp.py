# List Comprehensions

# Traditional way
numbers = [1, 2, 3, 4, 5]
squares = []
for n in numbers:
    squares.append(n**2)

# List comprehension way
squares_comp = [n**2 for n in numbers]

# With conditional logic
even_squares = [n**2 for n in numbers if n % 2 == 0]

print(f"Original: {numbers}")
print(f"Squares: {squares_comp}")
print(f"Even Squares: {even_squares}")
