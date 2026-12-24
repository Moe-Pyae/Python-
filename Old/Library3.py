class Book:
    def __init__(self, book_id, title,author,isbn,published_year):
        self.book_id = book_id
        self.title = title
        self.author = author 
        self.isbn = isbn
        self.published_year = published_year
    
book1 = Book('BID1','PythonBook','Jame','ISBN1','2020')
book2 = Book('BID2','JavaaBook','Jame','ISBN2','2021')
book3 = Book('BID3','PHPBook','Jame','ISBN3','2022')
book4 = Book('BID4','C++Book','Jame','ISBN4','2023')
book5 = Book('BID5','C#Book','Jame','ISBN5','2024')
library = [book1,book2,book3,book4,book5]