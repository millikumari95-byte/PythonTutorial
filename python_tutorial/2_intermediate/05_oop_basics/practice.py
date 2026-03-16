"""
Topic: OOP Basics
Classes, Objects, Attributes, and Methods.
"""

# Exercise 1: Simple Class
# Create a class 'Book' with 'title' and 'author' attributes.
class Book:
    pass

# Exercise 2: Class Methods
# Add a method 'get_description' to 'Book' that returns "Title by Author".
class BookWithMethod:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    def get_description(self):
        pass

# Exercise 3: Encapsulation
# Create a class 'Account' with a private attribute '__balance'.
# Add a method 'get_balance' to access it.
class Account:
    def __init__(self, balance):
        pass
    
    def get_balance(self):
        pass

if __name__ == "__main__":
    # Test Exercise 1
    b = Book("The Hobbit", "J.R.R. Tolkien")
    assert b.title == "The Hobbit"
    print("Exercise 1: Success!")

    # Test Exercise 2
    b2 = BookWithMethod("1984", "George Orwell")
    assert b2.get_description() == "1984 by George Orwell"
    print("Exercise 2: Success!")

    # Test Exercise 3
    acc = Account(1000)
    assert acc.get_balance() == 1000
    try:
        print(acc.__balance)
    except AttributeError:
        print("Exercise 3: Success (Attribute is private)!")
