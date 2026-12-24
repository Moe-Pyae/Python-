class Person:
    def __init__(self,name):
        self.name = name

    def show_name(self):
        print(f"Name : {self.name}")


class Father(Person):
    def __init__(self, name,job):
        Person.__init__(self,name)
        self.job = job

    def show_father_details(self):
        self.show_name()
        print(f"Job : {self.job}")


class Mother(Person):
    def __init__(self, name,hobby):
        Person.__init__(self,name)
        self.hobby = hobby

    def show_mother_details(self):
        self.show_name()
        print(f"Hobby : {self.hobby}")

class Child(Father,Mother):
    def __init__(self,name,job,hobby,school):
        Father.__init__(self,name,job)
        Mother.__init__(self,name,hobby)
        self.school = school

    def show_child_details(self):
        print(f"Child Name : {self.name}")
        print(f"School : {self.school}")
        print(f"Father's Job : {self.job}")
        print(f"Mother's Hobby : {self.hobby}")

child = Child("Jame","Engineer","Painting","BEHS1")
child.show_child_details()
