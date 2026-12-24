class ATM:
    def __init__(self , acc_id , acc_name, balance):
        self.__acc_id = acc_id
        self.acc_name = acc_name
        self.balance = balance

    def display(self):
            print(f"Id: {self.__acc_id}, Name: {self.acc_name}, Balance: ${self.balance}")

    def get_id(self):
        return self.__acc_id

    def set_id(self, new_id):
        if new_id <= 0:
            print("Invalid")
        else:
            self.__acc_id = new_id

id1 = ATM(12345, "Kyaw Kyaw", 1000.00)
id2 = ATM(16785, "Moe Moe", 1000.00)
id1.display()
id2.display()

print(id1.get_id())
id1.set_id(54321)
print(id1.get_id())