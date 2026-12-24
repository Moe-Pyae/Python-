class Fruit:
    def __init__(self, name , price , weight):
        self.name = name
        self.price = price
        self.weight = weight

    def display(self):
        print(f"Fruit: {self.name}")
        print(f"Price: ${self.price}")
        print(f"Weight: {self.weight}kg")
        print("-------------------------")

fruit1 = Fruit("Apple", 2.5, 0.3)
fruit2 = Fruit("Watermeloon", 39, 50)
fruit1.display()
fruit2.display()