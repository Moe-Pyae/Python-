books = ['Gone with the Wind','Wuthering Heights','Emma','Java Book','Python Book']

running = True
found = False

print("===============")
print("Welcome Library Managment System")
print("1.View All Book")
print("2.Find Book")
print("3.Add Book")
print("4.Delete Book")
print("5.Exit")
print("===============")

while running:
    opt = int(input("Which function you wanna do?: "))

    if opt == 1:
        print("***Book List***")
        for index,book in enumerate(books):
            print(f"{index + 1} : {book}")

    elif opt == 2:
        book_name = input("\n=>Enter you wanna find book: ")
        for book in books:
            if book == book_name:
                print(f"{book_name} is found at index {books.index(book_name)}")
                found = True
                break
        if not found:
            print(f"Not found")


    elif opt == 3:
        add_book = input("Enter you wanna add book: ")
        books.append(add_book)
        print("Added Successfully.")

    elif opt == 4:
        print("***Book List***")
        for index,book in enumerate(books):
            print(f"{index + 1} : {book}")
                
        index = int(input("Enter book number: ")) - 1
        books.pop(index)
        print("\n=>Deleted Successfully.")

    elif opt == 5:
        running = False
        print("Thank You for using our System")

    else:
        print("Invalid Value")

