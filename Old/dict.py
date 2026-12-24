
class Car:
    def __init__(self,color,wheels,brand,model):
        self.color = color
        self.wheels = wheels
        self.brand = brand
        self.model = model

    def drive(self):
            print("Car is driving")

    def reverse(self):
            print("Car is reversing")

    def turn(self):
            print("Car is turning")

    def display_info(self):
        print(f"Brand : {self.brand}")
        print(f"Color : {self.color}")
        print(f"Wheels : {self.wheels}")
        print(f"Model : {self.model}")

class ElectricCar(Car):
    def __init__(self, color, wheels, brand, model,range,capacity ) -> None:
        super().__init__(color, wheels, brand, model)
        self.range = range
        self.capacity = capacity

ev1 = ElectricCar(4,'White',2020,'Neta',450,30)

print(ev1.wheels)


