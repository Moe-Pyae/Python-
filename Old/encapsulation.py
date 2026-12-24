class Person:
    def __init__(self, name, age, job):
        self.name = name
        self.__age = age
        self.job = job


    # def get_age(self):
    #     return self.__age

    # def set_age(self,new_age):
    #     if new_age <= 0:
    #         print("Invalid")
    #     else:
    #         self.__age = new_age

p1 = Person("Aung",33,'student')
print(p1)

# print(p1.get_age())
# p1.set_age(22)

# print(p1.get_age())
