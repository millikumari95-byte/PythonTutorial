# Generator Function
def count_up_to(max_val):
    count = 1
    while count <= max_val:
        yield count
        count += 1

# Using the generator
counter = count_up_to(5)
print("Generator values:")
for num in counter:
    print(num)

# Generator Expression
squares_gen = (x**2 for x in range(5))
print(f"Generator expression output: {list(squares_gen)}")

# Iterator
my_list = [10, 20, 30]
it = iter(my_list)
print(f"Manual next: {next(it)}")
print(f"Manual next: {next(it)}")
