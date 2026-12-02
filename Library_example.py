books = ['Gone with the Wind','Wuthering Heights','Emma','Java Book','Python Book']
running = True
found = False
#welcome page 

print("======================")
print("   Welcome to LMS     ")
print("1. View Books")
print("2. Find Book")
print("3. Add Book")
print("4. Delete Book")
print("5. Exit")
print("======================")

while running:
    opt = int(input("\n=>Which Operation do you wanna do (1...5)? : "))
    if opt == 1:
        print("***Book List***")
        #                 (index,book)
        for index,book in enumerate(books):
            print(f"{index + 1} : {book}")

    elif opt == 2:
        book_name = input("\n=>Enter book name : ")
        for book in books:
            if book == book_name:
                print(f"{book_name} is found at index {books.index(book_name)}")
                found = True
                break 
        if not found:
            print(f"\n This book does not exist in this library.")

    elif opt == 3:
        new_book = input("\n=> Enter new book name : ")
        books.append(new_book)
        print("\nNew book is added successfully.")

    elif opt == 4: 
            print("***Book List***")
            
            for index,book in enumerate(books):
                print(f"{index + 1} : {book}")

            index = int(input("Enter book number: ")) - 1
            books.pop(index)
            print("\nBook is deleted successfully.")

    elif opt == 5:
            running = False 
            print("Thanks for using the program")
        
    else:
            print("Invalid Operation")