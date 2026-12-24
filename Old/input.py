user_name= "Moe Pyae"
pass_word= "123456"

print("Welcome to the login system!")

user_name = input("Enter your username: ")
pass_word = input("Enter your password: ")

result= user_name == "Moe Pyae" and pass_word == "123456"
if result:
    print("Login successful:", result)
else:
    print("Login failed:", result)
