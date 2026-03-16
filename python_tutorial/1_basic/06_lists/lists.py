# --- 1. Basic List Operations ---
x = [3, 5, 7, 8, 80]
print(f"Original list x: {x}")

# Indexing (Accessing elements)
print(f"First element: {x[0]}")

# len() function
print(f"Length of x: {len(x)}")


# --- 2. Adding & Modifying Elements ---
# insert() function: Adds 'tom' at index 2
x.insert(2, 'tom')
print(f"After insert: {x}")

# append() function: Adds 10 to the end of w
w = [12, 2, 3, 4, 5, 6, 2]
w.append(10)
print(f"After append: {w}")

# copy() function: Creates a duplicate
t = w.copy()
print(f"Copy of w: {t}")

# count() function: Counts occurrences of 2
u = t.count(2)
print(f"Count of 2 in t: {u}")


# --- 3. Removing Elements ---
# remove() function: Removes the FIRST occurrence of a value
x.remove("tom")
print(f"After remove: {x}")

# pop() function: Removes the last element (default)
x.pop()
print(f"After pop: {x}")

# del keyword: Deletes element at specific index
y = [1, 2, 3, 5, 4]
del y[4]
print(f"After del: {y}")

# clear() function: Empties the entire list
y.clear()
print(f"After clear: {y}")


# --- 4. Organizing Elements ---
# sort() function: Arranges in ascending order
e = [12, 23, 14, 56]
e.sort()
print(f"After sort: {e}")

# reverse() function: Reverses the current order
r = [34, 56, 23, 12, 78]
r.reverse()
print(f"After reverse: {r}")
