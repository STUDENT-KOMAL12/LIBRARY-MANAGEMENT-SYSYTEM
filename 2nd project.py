class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True

class Library:
    def __init__(self):
        self.books = []  

    def add_book(self, book):
        self.books.append(book)
        print("book added successfully.")

    def display_book(self):
        if len(self.books) == 0:
            print("no book available.")

            return2
    
        print("\nBook List")
        print("-" * 40)  

        for book in self.books:
            if book.available:
                status = "available"
            else:
                status = "isused"

            print(f"book_id: {book.book_id}")
            print(f"title: {book.title}")
            print(f"author: {book.author}")
            print(f"status: {status}")     
            print("-" * 40)

    def issue_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.available:
                    book.available = False
                    print("book issued successfully.")
                else:
                    print("book is already issued.")
                return    
        print("book not found.")

    def return_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if not book.available:
                    book.available = True
                    print("book returned successfully.")
                else:
                    print("book is already available.")
                return 
        print("book not found.")

library = Library()  

while True:
    print("\n-------LIBRARY MANAGEMENT SYSTEM-------")
    print("1. add book")
    print("2. display book")
    print("3. issue book")
    print("4. return book")
    print("5. exit")

    choice = int(input("Enter your choice:"))

    if choice == 1:
        book_id = int(input("enter book id:"))
        title = input("enter book title:")
        author = input("enter author name:")
        book = Book(book_id, title, author)
        library.add_book(book)

    elif choice == 2:
        library.display_book()    

    elif choice == 3:
        book_id = int(input("enter book id to issue:")) 
        library.issue_book(book_id) 

    elif choice == 4:
        book_id = int(input("enter book id to return:"))
        library.return_book(book_id) 

    elif choice == 5:
        print("Thank you")
        break

    else:
        print("invalid choice")
