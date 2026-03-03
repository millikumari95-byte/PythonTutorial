# Creating a list
my_list = ["a", "b", "c", "d"]

# Accessing elements
print(f"First: {my_list[0]}")
print(f"Last: {my_list[-1]}")

# Slicing [start:stop:step]
print(f"Slice 0-2: {my_list[0:3]}")

# Modifying
my_list.append("e")
my_list.insert(1, "x")
my_list.remove("b")
pop_val = my_list.pop()

print(f"Final List: {my_list}")
print(f"Popped: {pop_val}")
