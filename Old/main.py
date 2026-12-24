class Vehicle:
    def __init__(self,speed,capacity):
        self.speed = speed
        self.capacity = capacity

    def display_info(self):
        print(f"Speed : {self.speed}")
        print(f"Capacity : {self.capacity}")


class Car(Vehicle):
    def __init__(self, speed, capacity,number_doors):
        super().__init__(speed, capacity)
        self.number_doors = number_doors

    def display_car_info(self):
        self.display_info()
        print(f"Number of Doors : {self.number_doors}")



class MotorCycle(Vehicle):
    def __init__(self, speed, capacity,handlerbar_type):
        super().__init__(speed, capacity)
        self.handlebar_type = self.handlebar_type

    def display_cycle_info(self):
        self.display_info()
        print(f"Handlebar Type : {self.handlebar_type}")

car1 = Car(100,30,4)
car1.display_car_info()