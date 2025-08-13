class Vehicle:
    def start(self):
        print("Vehicle started")

class Car(Vehicle):
    def honk(self):
        print("Car honking")

my_car = Car()
my_car.start()  # From Vehicle
my_car.honk()   # From Car
