class Base:
    def feature1(self):
        print("Feature from Base")

class Derived1(Base):
    def feature2(self):
        print("Feature from Derived1")

class Derived2(Base):
    def feature3(self):
        print("Feature from Derived2")

class Derived3(Derived1, Derived2):  # Multiple inheritance
    def feature4(self):
        print("Feature from Derived3")

d = Derived3()
d.feature1()  # From Base
d.feature2()  # From Derived1
d.feature3()  # From Derived2
d.feature4()  # From Derived3
