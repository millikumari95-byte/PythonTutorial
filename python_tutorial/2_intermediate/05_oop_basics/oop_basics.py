# =================================================================
# MODULE 05: OBJECT-ORIENTED PROGRAMMING (BASICS)
# =================================================================

# --- SECTION 0: OBJECT AND MEMORY ADDRESS ---

class computer:                                   # class (blueprint)
    pass                                          # placeholder

c1=computer()                                     # creating object c1
c2=computer()                                     # creating object c2

print(id(c1))                                     # prints unique memory address of c1


# --- SECTION 1: CALLING METHODS ---

class Computer:                                   # class
    def config(self):                             # method
        print("i5,16gb,1TB")                      # action of method

com1=Computer()                                   # creating object com1

Computer.config(com1)                             # calling method by passing object explicitly


# --- SECTION 2: THE __init__ METHOD ---

class computer:                                   # class

      def __init__(self):                         # constructor method
         print("in init")                         # prints when object is created

      def config(self):                           # method
        print("i5,16gb,1TB")                      # self is special object which we are passing.

com1=computer()                                   # object creation (triggers __init__)
com2=computer()                                   # object creation (triggers __init__)


com1.config()                                     # calling method for com1
com2.config()                                     # calling method for com2


# --- SECTION 3: DEFAULT ATTRIBUTES ---

class Computer:                                   # class
    def __init__(self):                           # constructor
        self.name="Navin"                      # assigning default value to name
        self.age=28                            # assigning default value to age


c1=Computer()                                     # creating object c1
c2=Computer()                                     # creating object c2

print(c1.name,c1.age)                             # printing c1 data
print(c2.name,c2.age)                             # printing c2 data

# --- EXECUTION FLOW FOR SECTION 3 ---
# 1. 'class Computer:' is defined in memory.
# 2. 'c1 = Computer()' is called.
# 3. Python allocates memory for 'c1'.
# 4. Python jumps to '__init__(self)'. Here, 'self' is 'c1'.
# 5. 'c1.name' is set to "Navin" and 'c1.age' to 28.
# 6. 'c2 = Computer()' is called.
# 7. Python allocates a DIFFERENT memory space for 'c2'.
# 8. Python jumps to '__init__(self)'. Here, 'self' is 'c2'.
# 9. 'c2.name' is set to "Navin" and 'c2.age' to 28.
# 10. The print statements fetch data from the respective memory of c1 and c2.


# --- SECTION 4: __init__ WITH ARGUMENTS ---

class Computer:                                   # class

    def __init__(self,cpu,ram):                   # constructor with arguments
        self.cpu=cpu                              # assigning input cpu to object attribute
        self.ram=ram                              # assigning input ram to object attribute

    def config(self):                             # method
        print("i5,16gb,1TB")                      # self is special object which we are passing.

com1=Computer('i5',16)                            # passing 'i5' and 16 to __init__
com2=Computer('Ryzen 3',8)                        # passing 'Ryzen 3' and 8 to __init__


com1.config()                                     # calling method for com1
com2.config()                                     # calling method for com2


# --- EXPLANATION OF TERMS ---
# 1. self: It represents the instance (object) of the class. It allows 
#    the code to know which specific object's data to work with.
# 2. __init__: It is a special method (constructor) that runs 
#    automatically whenever a new object is created. It is used to 
#    initialize the object's variables.
