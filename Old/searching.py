students = ['Aungaung','Maung','Kyaw','KoKo','BoBo']

student = 'Maung'

index = 0

while index < len(students):
    if students[index] == student:
        print("Student found")
        break
    else:
        print("Student not found!")
    index += 1