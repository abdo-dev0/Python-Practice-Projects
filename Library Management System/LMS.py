class Book:
    def __init__(self,title,author,is_borrowed):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed

books = []
python_basics = Book('Python Basics','John',False)
ml_basics = Book('ML Basics','Ahmed',True)
books.append(python_basics)
books.append(ml_basics)

def view_books():
    for book in books:
        print(book.title)
        print(book.author)
        print(book.is_borrowed)
        print('-------')

def add_book():
    title = input('title of the book to add:')
    author = input('author:')
    is_borrowed = False
    found = False
    for book in books:
        if title == book.title:
            found = True
            break
    if not found:
        new_book = Book(title, author, is_borrowed)
        books.append(new_book)
        print('book added')
    else:
        print('dont repeat pls!')

def search_book():
    wantBook = input('title of the book to search:')
    found = False
    for book in books:
        if book.title == wantBook:
            print('the book is here')
            print(book.title)
            print(book.author)
            print(book.is_borrowed)
            found = True
            break
    if not found:
        print('the book is not here')

def borrow_book():
    borrowBook = input('title of the book to check:')
    found = False
    for book in books:
        if book.is_borrowed == False and book.title == borrowBook:
            print('you can take it')
            print(book.title)
            print(book.author)
            print(book.is_borrowed)
            book.is_borrowed = True
            found = True
            break

        elif book.is_borrowed == True and book.title == borrowBook:
            print('the book is borrowed')
            found = True
            break
    if not found:
        print('the book is not here')


def return_book():
    returnBook = input('title of the book to return:')
    found = False
    for book in books:
        if book.title == returnBook and book.is_borrowed == True:
            print('OK')
            book.is_borrowed = False
            found = True
            break
        elif book.title == returnBook and book.is_borrowed == False:
            print('the book is already here!')
            found = True
            break
    if not found:
        print('the book is not here')


def menu():
    while True:
        print('1.add book')
        print('2.view book')
        print('3.search book')
        print('4.borrow book')
        print('5.return book')
        print('6.exit')
        number = input('choose number:')
        if number == '1':
            add_book()

        elif number == '2':
            view_books()

        elif number == '3':
            search_book()

        elif number == '4':
            borrow_book()

        elif number == '5':
            return_book()

        elif number == '6':
            break

        else:
            print('invalid choice!')


#add_book()
#view_books()
#search_book()
#borrow_book()
#return_book()
menu()














