# student = {
#     'name' :"John Doe",
#     'age' : 20,
#     'course' : ["Math", "Physics"]
# }

# print(student['name'])

# try:
#     print(student['address'])
# except KeyError:
#     print("Address not found")
# finally:
#     print("Execution completed")

# print(student['age'])

#############################

try:
    file = open("data.txt", "r")
except FileNotFoundError:
    file = open("data.txt", "w")
finally:
    file.close()
