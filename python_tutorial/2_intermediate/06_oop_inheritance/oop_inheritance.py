# =================================================================
# MODULE 06: INHERITANCE AND POLYMORPHISM
# =================================================================

# --- SECTION 0: SINGLE LEVEL INHERITANCE ---

class A:                                          # 1. Super Class (Parent)
    def feature1(self):                           # 2. Method in A
        print("Feature 1 working")

    def feature2(self):                           # 3. Method in A
        print("Feature 2 working")

class B(A):                                       # 4. Sub Class (Child) - Inherits from A
    def feature3(self):                           # 5. Method in B
        print("Feature 3 working")

    def feature4(self):                           # 6. Method in B
        print("Feature 4 working")

a1 = A()                                          # 7. Create object of A
a1.feature1()                                     # 8. Accesses its own method
a1.feature2()                                     # 9. Accesses its own method

b1 = B()                                          # 10. Create object of B
b1.feature1()                                     # 11. Accesses inherited method from A
b1.feature2()                                     # 12. Accesses inherited method from A
b1.feature3()                                     # 13. Accesses its own method
b1.feature4()                                     # 14. Accesses its own method


# --- SECTION 1: MULTI-LEVEL INHERITANCE ---

class C(B):                                       # 1. Sub Class (Grandchild) - Inherits from B (and A)
    def feature5(self):                           # 2. Method in C
        print("Feature 5 working")

c1 = C()                                          # 3. Create object of C
c1.feature1()                                     # 4. Accesses method from A (Grandparent)
c1.feature3()                                     # 5. Accesses method from B (Parent)
c1.feature5()                                     # 6. Accesses its own method


# --- SECTION 2: MULTIPLE INHERITANCE ---

class X:                                          # 1. Super Class X
    def f1(self):
        print("X working")

class Y:                                          # 2. Super Class Y
    def f2(self):
        print("Y working")

class Z(X, Y):                                    # 3. Sub Class Z - Inherits from both X and Y
    def f3(self):
        print("Z working")

z1 = Z()                                          # 4. Create object of Z
z1.f1()                                           # 5. Accesses X
z1.f2()                                           # 6. Accesses Y
z1.f3()                                           # 7. Accesses Z


# --- DEEP EXPLANATION ---
# 1. Inheritance: It is the mechanism by which one class (Subclass) can 
#    acquire the properties and features of another class (Super Class).
# 2. Single Level: A -> B (B inherits from A).
# 3. Multi-level: A -> B -> C (C inherits from B, and B inherits from A).
# 4. Multiple: (X, Y) -> Z (Z inherits from both X and Y at the same time).
