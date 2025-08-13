'''What is Abstraction?
Abstraction is about hiding unnecessary details and exposing only the essential features of
 an object.
It focuses on what an object does, not how it does it.

Think of it like driving a car:

You know how to use the steering wheel, pedals, and gear.

You don’t need to know how the engine, fuel injection, or transmission work internally.

Why Use Abstraction?
Simplifies complex systems — you deal with only the important parts.

Improves maintainability — you can change internal details without breaking outside code.

Enhances security — internal implementation is hidden.

Promotes modularity — code is divided into layers of responsibility.

Abstraction in Python
Python achieves abstraction using abstract classes and interfaces (through the abc module — Abstract Base Classes).

Key points:

An abstract class cannot be instantiated directly.

It may contain abstract methods (declared but not implemented).

Subclasses must implement the abstract methods.
concrete method is a method which consists implementation but not abstract method'''

from abc import ABC, abstractmethod

class Shape(ABC):  # Abstract class
    @abstractmethod
    def area(self):  # Abstract method
        pass
    
    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

# shape = Shape()  # ❌ Error: Can't instantiate abstract class
rect = Rectangle(5, 10)
print("Area:", rect.area())         # 50
print("Perimeter:", rect.perimeter())  # 30
'''Real-Life Analogy
ATM Machine

Abstraction: You know you can withdraw money, check balance, deposit money — but you don’t know how the backend processes it.

Encapsulation: Your account balance and PIN are stored securely inside the system, not accessible directly.'''