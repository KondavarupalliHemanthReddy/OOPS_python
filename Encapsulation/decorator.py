'''
Using @property Decorator
Python offers a cleaner, more Pythonic way using @property for getters and setters.
This way, you access attributes like variables while still keeping validation.
'''
class Person:
    def __init__(self, name):
        self.__name = name
    
    @property
    def name(self):  # Getter
        return self.__name
    
    @name.setter
    def name(self, new_name):  # Setter
        if isinstance(new_name, str) and new_name.strip():
            self.__name = new_name
        else:
            print("Invalid name!")

p = Person("Alice")
print(p.name)   # Alice (getter)

p.name = "Bob"  # (setter)
print(p.name)   # Bob

p.name = ""     # Invalid name!

'''Why this is better:

No need to call get_name() or set_name() — the syntax is cleaner.

Still has the same level of control over data.'''