class ElectronicDevice:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def device_info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}") 
        print(f"Price: ${self.price:.2f}")

    def apply_discount(self, discount_percentage):
        return self.price * (1 - discount_percentage / 100)

class Smartphone(ElectronicDevice):
    def __init__(self, brand, model, price, os):
        super().__init__(brand, model, price)
        self.os = os

    def device_info(self):
        super().device_info()
        print(f"Operating System: {self.os}")

class Laptop(ElectronicDevice):
    def __init__(self, brand, model, price, ram):
        super().__init__(brand, model, price)
        self.ram = ram

    def device_info(self):
        super().device_info()
        print(f"RAM: {self.ram} GB")

if __name__ == "__main__":
    print("--- Demonstrating Electronic Devices with Inheritance ---")

    smartphone = Smartphone("Apple", "iPhone 13", 999.99, "iOS")
    laptop = Laptop("Dell", "XPS 15", 1499.99, 16)

    smartphone.device_info()
    print(f"Discounted Smartphone Price (15%): ${smartphone.apply_discount(15):.2f}")
    print("----------------------------------")

    laptop.device_info()
    print(f"Discounted Laptop Price (20%): ${laptop.apply_discount(20):.2f}")
    print("----------------------------------")
    