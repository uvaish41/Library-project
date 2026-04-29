from library.data import load_books, save_books, load_issued, save_issued

def add_book():
    books = load_books()
    name = input("Enter book name: ")
    books.append(name)
    save_books(books)
    print(name, "added successfully")

def show_books():
    books = load_books()
    if len(books) == 0:
        print("No books available")
    else:
        print("\nAvailable Books:")
        for b in books:
            print("-", b)

def issue_book():
    books = load_books()
    issued = load_issued()

    if len(books) == 0:
        print("No books available")
        return

    show_books()
    name = input("Enter book to issue: ")

    if name in books:
        books.remove(name)
        issued.append(name)
        save_books(books)
        save_issued(issued)
        print(name, "issued successfully")
    else:
        print("Book not available")

def return_book():
    books = load_books()
    issued = load_issued()

    name = input("Enter book to return: ")

    if name in issued:
        issued.remove(name)
        books.append(name)
        save_books(books)
        save_issued(issued)
        print(name, "returned successfully")
    else:
        print("This book was not issued")