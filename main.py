from library.operations import add_book, show_books, issue_book, return_book

def menu():
    while True:
        print("\n===== LIBRARY MENU =====")
        print("1. Add Book")
        print("2. Show Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            show_books()
        elif choice == "3":
            issue_book()
        elif choice == "4":
            return_book()
        elif choice == "5":
            print("Thank you!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    menu()