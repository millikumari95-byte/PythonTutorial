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

# For-Else Construct
# The 'else' block executes ONLY IF the loop finishes without hitting a 'break'.
# This is often used for search loops where you want to know if something was NOT found.
print("\nFor-Else Loop (Even numbers 2-28):")
for number in range(2, 30, 2):
    print(number)
else:
    # If the loop completes normally, this runs:
    print("Loop finished successfully (no break encountered).")

# Better way (if no break is involved, just put it after the loop):
print("\nCleaner version (if you just want a final message):")
for number in range(2, 30, 2):
    print(number)
print("Finished!")

