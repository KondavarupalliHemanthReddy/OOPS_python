

'''Duck Typing (Python-specific)
Python is dynamic, so if two unrelated classes have the same method name, they can still be used interchangeably.'''
class Duck:
    def swim(self):
        print("Duck swimming")

class Fish:
    def swim(self):
        print("Fish swimming")

for obj in [Duck(), Fish()]:
    obj.swim()  # No need to check type