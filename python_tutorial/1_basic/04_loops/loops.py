# For Loop (on a range)
print("For loop 1-5:")
for i in range(1, 6):
    print(i)

# For Loop (on a list)
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")

# While Loop
count = 0
print("While loop count:")
while count < 3:
    print(count)
    count += 1

# Break and Continue
print("Using continue (skip 2):")
for i in range(5):
    if i == 2:
        continue
    print(i)
