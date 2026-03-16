# 06: Lists

## Explanation
Lists are ordered, mutable (changeable) collections of items that allow duplicate elements.

### 1. Basic Operations
- **`len()`**: Returns the total number of items in the list.
- **Index Access**: Access items using `list[index]` (starting from 0).

### 2. Adding & Modifying Elements
- **`append(value)`**: Adds an item to the end of the list.
- **`insert(index, value)`**: Adds an item at a specific position.
- **`copy()`**: Returns a shallow copy of the list (useful for creating a backup).

### 3. Removing Elements
- **`remove(value)`**: Removes the first occurrence of a specific value.
- **`pop()`**: Removes and returns the last item (or an item at a specific index).
- **`del list[index]`**: A Python keyword that deletes an item at a specific index.
- **`clear()`**: Removes all items from the list, leaving it empty.

### 4. Organizing Elements
- **`sort()`**: Sorts the list in ascending order (modifies the original list).
- **`reverse()`**: Reverses the order of the items in the list (modifies the original list).
- **`count(value)`**: Returns the number of times a value appears in the list.

## Interview Questions
1. **What is the difference between `append()` and `extend()`?**
   - `append()` adds its argument as a single element to the end of a list. `extend()` iterates over its argument, adding each element to the list.
2. **What is the difference between `remove()` and `pop()`?**
   - `remove()` deletes a specific *value*, while `pop()` deletes and returns an item based on its *index* (default is the last one).
3. **What is the difference between `del` and `clear()`?**
   - `del` can remove a specific item or the entire list object, whereas `clear()` only empties the contents of the list but the list object remains.
4. **How do you reverse a list?**
   - Using `list.reverse()` (in-place), `[::-1]` (slicing), or the `reversed()` function.
