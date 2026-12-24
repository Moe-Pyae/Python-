import random

num_secret = random.randint(1,30)
print(num_secret)
# num_secret =  11
print("Welcome")
guess = 0

while guess != num_secret:
    attempt = 1
    guess = int(input("Enter Guessing number  between 1 to 100: "))
    if guess < num_secret:
        print("Too low")
    elif guess > num_secret:
        print("Too high")
    else:
        print("You win")
        print(f"You won the game wint {attempt} attempt")
   

