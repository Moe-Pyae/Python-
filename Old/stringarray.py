person_info = ["John Doe", 30, "Engineer", "New York"]

print(person_info)


person_info.append("USA")  # Adding a new element to the list
person_info.append("BSc Computing")

person_info.insert(2, "Software Developer")  # Inserting an element at index 2
print(person_info)  # Output: ['John Doe', 30, 'Engineer', '

person_info.remove("Engineer")  # Removing an element from the list
print(person_info)  # Output: ['John Doe', 30, 'Software Developer', 'New York', 'USA', 'BSc Computing']

major =person_info.pop()
print(person_info)  # Output: ['John Doe', 30, 'Software Developer', 'New York', 'USA'] 
print(major)  # Output: BSc Computing
