class Animal:
    def make_sound(self):
        print("Making General Sound.")

class Dog(Animal):
    def make_sound(self):
        print("Woo Woo")

class Cat(Animal):
    def make_sound(self):
        print("Meow Meow")

obj1 = Dog()
obj2 = Cat()

obj1.make_sound()
obj2.make_sound()
        