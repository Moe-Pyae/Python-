password = 123456
guess = 0

while guess != password:
    guess = int(input("Enter your password: "))
    if guess == password:
        print("Welcome")
    else:
        print("Try again")