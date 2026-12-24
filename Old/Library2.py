from Library3 import library,book

def view_books():
    if len(library) == 0:
        print("No books available in the library.")
    else:
        print("{:<10} {:<30} {:<30} {:<20} {:<15}".format('Book ID', 'Title', 'Author', 'ISBN', 'Published Year'))
        print("="*110)

        for book in library:
            print("{:<10} {:<30} {:<30} {:<20} {:<15}".format(book.book_id, book.title, book.author,book.isbn, book.published_year))
    print()

def add_book():
    book_id = input("Enter the Book ID: ")
    for book in library:
        if book.book_id == book_id:
            print("Book with this ID already exists.")
            break
    else:
        title = input("Enter the book title: ")
        author = input("Enter the book author: ")
        isbn = input("Enter the book ISBN: ")
        published_year = input("Enter the book published year: ")
        new_book = Book( book_id,title,  author,  isbn,  published_year)
        library.append(new_book)
        print("Book added successfully.\n")

# Function to remove a book
def remove_book():
    book_id = input("Enter the Book ID to remove: ")
    for book in library:
        if book.book_id == book_id:
            library.remove(book)
            print("Book removed successfully.\n")
            break
    else:
        print("Book not found.\n")

def edit_book():
    book_id = input("Enter the Book ID to edit: ")
    for book in library:
        if book.book_id == book_id:
            book.title = input("Enter the new book title: ")
            book.author = input("Enter the new book author: ")
            book.isbn = input("Enter the new book ISBN: ")
            book.published_year = input("Enter the new book published year: ")
            print("Book updated successfully.\n")
            break
    else:
        print("Book not found.\n")