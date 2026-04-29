BOOK_FILE = "storage/books.txt"
ISSUED_FILE = "storage/issued.txt"

def load_books():
    try:
        with open(BOOK_FILE, "r") as f:
            return f.read().splitlines()
    except:
        return []

def save_books(books):
    with open(BOOK_FILE, "w") as f:
        for b in books:
            f.write(b + "\n")

def load_issued():
    try:
        with open(ISSUED_FILE, "r") as f:
            return f.read().splitlines()
    except:
        return []

def save_issued(issued):
    with open(ISSUED_FILE, "w") as f:
        for b in issued:
            f.write(b + "\n")