from datetime import date, timedelta

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) in [10, 13]


class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []
        self.fine_balance = 0


class Library:
    loan_days = 14

    def __init__(self):
        self.books = []
        self.members = []
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):
        cls.loan_days = days

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully! More stories to explore.")

    def add_member(self, member):
        self.members.append(member)
        print("Welcome aboard! Happy reading.")

    def search_book(self, keyword):
        found = False

        for book in self.books:
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                status = "Available" if book.available else "Already borrowed"
                print(book.title, "-", book.author, "-", status)
                found = True

        if not found:
            print("Oops! No matching book found.")

    def issue_book(self, member_id, isbn):
        for member in self.members:
            if member.member_id == member_id:
                for book in self.books:
                    if book.isbn == isbn:
                        if not book.available:
                            print("Oops! Someone is already reading this one.")
                            return

                        if len(member.borrowed_books) >= 3:
                            print("Whoa! Return a book before borrowing another.")
                            return

                        book.available = False
                        due_date = date.today() + timedelta(days=self.loan_days)
                        member.borrowed_books.append((book, due_date))
                        self.transactions.append("Issued: " + book.title)

                        print("Yay! Book issued successfully. Happy reading!")
                        print("Return by:", due_date)
                        return

                print("Book not found. Try another ISBN!")
                return

        print("Member not found. Check the ID again!")

    def return_book(self, member_id, isbn):
        for member in self.members:
            if member.member_id == member_id:
                for item in member.borrowed_books:
                    book, due_date = item

                    if book.isbn == isbn:
                        today = date.today()
                        late_days = max(0, (today - due_date).days)
                        fine = late_days * 5

                        member.fine_balance += fine
                        book.available = True
                        member.borrowed_books.remove(item)

                        self.transactions.append("Returned: " + book.title)

                        print("Thanks for returning the book!")
                        print("Late fine:", fine)
                        print("Total fine balance:", member.fine_balance)
                        return

                print("This book isn't in your borrowed list!")
                return

        print("Member not found!")

    def show_books(self):
        print("\nBOOK COLLECTION")

        for book in self.books:
            status = "Available" if book.available else "Issued"
            print(book.title, "-", book.author, "-", status)


library = Library()

library.add_book(Book("Python Basics", "John", "1234567890"))
library.add_book(Book("Java Programming", "James", "1234567890123"))
library.add_book(Book("Data Structures", "Mark", "9876543210"))

library.add_member(Member("Alice", 101))
library.add_member(Member("Bob", 102))

while True:
    print("\n===== LIBRARY MANAGEMENT =====")
    print("1. View Books")
    print("2. Search Book")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. View Transactions")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.show_books()

    elif choice == "2":
        keyword = input("Enter title or author: ")
        library.search_book(keyword)

    elif choice == "3":
        member_id = int(input("Enter member ID: "))
        isbn = input("Enter ISBN: ")

        if Book.validate_isbn(isbn):
            library.issue_book(member_id, isbn)
        else:
            print("Invalid ISBN! Please check again.")

    elif choice == "4":
        member_id = int(input("Enter member ID: "))
        isbn = input("Enter ISBN: ")
        library.return_book(member_id, isbn)

    elif choice == "5":
        print("\nTRANSACTION HISTORY")

        if len(library.transactions) ==