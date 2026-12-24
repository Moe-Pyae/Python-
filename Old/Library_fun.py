

#welcome page 
def view_book():
    print(f"\n{'***Book List***':^50}")

    print(f"{'Book ID':<10}{'Title':<20}{'Author':<15}{'Pages':<10}")

    for book in books:
        print(f"{book['id']:<10} \t  {book['title']:<20} \t {book['author']:<15} \t {book['pages']:<10}")


def find_book():
    #  found = False
     book_id = input("\n=>Enter book id : ")
     for book in books:
        if book_id == book['id']:
            print(f"ID : {book['id']}")
            print(f"Title : {book['title']}")
            print(f"Author : {book['author']}")
            print(f"Pages: {book['pages']}")
            return
            # found = True
            # break 
            #  if not found:
     print(f"\n This book does not exist in this library.")

def add_book():
    global book_counter
    new_id = f"book{book_counter}"
    book_counter += 1
    # if len(books) > 0:
    #     last_book = books[-1]
    #     last_id = last_book['id']
    #     prefix_text = last_id[0:4]
    #     real_id = int(last_id[4:])
    #     actual_id = real_id +1
    #     id = prefix_text + str(actual_id)
    # else:
    #     id = 'book1'
    title = input ("Enter book title: " )
    author = input ("Enter author name: " )
    pages = input ("Enter page number: " )
    new_book = {
            'id' : id,
            'title' : title,
            'author' : author,
            'pages' : pages   
     }
    books.append(new_book)
    print('\n Added successfully.')



def remove_book():
    removed = False
    view_book()
    book_id = input("Enter Book id : ")
    for book in books:
         if book['id'] == book_id:
              books.remove(book)
              print('\n removed Successfully')
              return
    print("not exist")

    # for i in range(len(books)):
    #      if books[i]['id'] == id:
    #           books.pop(i)
    #           removed = True
    #           break


def main():
    print("======================")
    print("   Welcome to LMS     ")
    print("1. View Books")
    print("2. Find Book")
    print("3. Add Book")
    print("4. Delete Book")
    print("5. Exit")
    print("======================")

    options = {
         1: view_book,
         2: find_book,
         3: add_book,
         4: remove_book
    }

    while True:
        opt = int(input("\n=>Which Operation do you wanna do (1...5)? : "))
        if 1 <= opt <= 5:
            if opt == 5:
                 print("Thanks for using program!")
                 break
            options[opt]()
        else:
                print("Invalid Operation")


books = [
          {
                'id' : 'book1',
                'title' : 'Python Book',
                'author' : 'Kyaw Kyaw',
                'pages' : 299
          },
          { 
                'id' : 'book2',
                'title' : 'Java Book',
                'author' : 'Aung Aung',
                'pages' : 299
            },
          {
                'id' : 'book3',
                'title' : 'Golang Book',
                'author' : 'Paing Paing',
                'pages' : 299   
          }
    ]

book_counter = len(books) + 1
main()

