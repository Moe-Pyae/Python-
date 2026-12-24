class Person:
    def __init__(self,name,age) -> None:
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}, age: {self.age}")

class Employee(Person):
    def __init__(self, name, age,Emp_id):
        super().__init__(name, age)
        self.Emp_id = Emp_id

    def display_emp_info(self):
        self.display_info()
        print(f"Emp id : {self.Emp_id}")

class Manager(Employee):
    def __init__(self, name, age, Emp_id,group):
        super().__init__(name, age, Emp_id)
        self.group = group

    def dis_man_info(self):
        self.display_emp_info()
        print(f"Manager : {self.group}")

mgr = Manager( "Aung",30,"E-11", "IR")
mgr.dis_man_info()
