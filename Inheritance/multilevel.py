class Grandparent:
    def feature1(self):
        print("Feature from Grandparent")

class Parent(Grandparent):
    def feature2(self):
        print("Feature from Parent")

class Child(Parent):
    def feature3(self):
        print("Feature from Child")

c = Child()
c.feature1()  # From Grandparent
c.feature2()  # From Parent
c.feature3()  # From Child
