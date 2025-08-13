'''In Python, super() is a built-in function that provides a way to refer to the parent
 or superclass from a child or subclass. It is primarily used in the context of inheritance
   to access methods and properties of the parent class, especially when those methods or
     properties have been overridden in the child class. 
'''
class Parent:
        def __init__(self, name):
            self.name = name

class Child(Parent):
        def __init__(self, name, age):
            super().__init__(name)  # Calls Parent's __init__
            self.age = age
        def show(self):
              return f'name:{self.name} age:{self.age}'
obj=Child('hemanth',16)
print(obj.show())
# class A:
#     def show(self):
#         print("Class A")

# class B(A):
#     def show(self):
#         super().show()
#         print("Class B")

# class C(A):
#     def show(self):
#         super().show()
#         print("Class C")

# class D(B, C):
#     def show(self):
#         super().show()
#         print("Class D")

# d = D()
# d.show()
# class Parent:
#     def display(self):
#         print("This is Parent's display method.")

# class Child(Parent):
#     def display(self):
#         super().display()  # Calls Parent's display method
#         print("This is Child's display method.")

# c = Child()
# c.display()

