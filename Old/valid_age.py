valid_age = False

while not valid_age:
    age = input("Please enter your age: ")
    if age.isdigit() and int(age) > 0:
        valid_age = True
    else:
        print("Invalid age  enter the valid one")