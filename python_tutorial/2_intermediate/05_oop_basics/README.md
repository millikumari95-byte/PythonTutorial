# 05: Object-Oriented Programming (Basics)

## Explanation
Object-Oriented Programming (OOP) is a paradigm that uses "objects" to represent data and behavior.

- **Class**: A blueprint or template for creating objects.
- **Object**: A specific instance of a class.
- **Attributes**: Variables that hold data for an object. They define the "state" of an object.
- **Behaviour / Actions (Methods)**: Functions defined inside a class that perform actions. They define the "behavior" of an object.

### The Four Pillars of OOP:
1. **Encapsulation**: Bundling data (attributes) and methods that operate on that data into a single unit (class) and restricting direct access to some components (using private attributes).
2. **Abstraction**: Hiding complex implementation details and showing only the necessary features of an object.
3. **Inheritance**: (Covered in the next module)
4. **Polymorphism**: (Covered in the next module)

### `__init__` and `self`:
- **`__init__`**: A special method (constructor) that initializes a new object's state.
- **`self`**: A reference to the current instance of the class, used to access attributes and methods.

## Interview Questions
1. **What is the difference between a Class and an Object?**
   - A class is a blueprint; an object is a real-world instance created from that blueprint.
2. **What are attributes and methods?**
   - Attributes are properties/data, while methods are behaviors/actions.
3. **What is Encapsulation in Python?**
   - The practice of hiding internal details (using `_` or `__`) to protect the data from outside interference.
4. **What is Abstraction?**
   - Simplifying complex reality by modeling classes appropriate to the problem, focusing on *what* an object does rather than *how* it does it.
