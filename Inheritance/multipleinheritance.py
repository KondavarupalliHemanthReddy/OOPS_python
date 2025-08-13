class Engine:
    def engine_info(self):
        print("Engine details")

class Wheels:
    def wheel_info(self):
        print("Wheel details")

class Car(Engine, Wheels):
    pass

c = Car()
c.engine_info()
c.wheel_info()
