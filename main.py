from database import initialize_database
from queries import (
    all_books, books_by_member, members_by_book, overdue_books,
    add_member, add_book, borrow_book, return_book
)

def show_menu():
    print("\n" + "="*50)
    print("       ZENVORA AI LIBRARY MANAGEMENT")
    print("="*50)
    print("1. View all books")
    print("2. Find books by a member")
    print("3. Find members who borrowed a book")
    print("4. Show overdue books")
    print("5. Add new member")
    print("6. Add new book")
    print("7. Borrow a book")
    print("8. Return a book")
    print("9. Exit")
    print("="*50)

def main():
    initialize_database()   # ensures tables exist and sample data loaded if first run

    while True:
        show_menu()
        choice = input("Enter your choice (1-9): ").strip()
        if choice == '1':
            all_books()
        elif choice == '2':
            books_by_member()
        elif choice == '3':
            members_by_book()
        elif choice == '4':
            overdue_books()
        elif choice == '5':
            add_member()
        elif choice == '6':
            add_book()
        elif choice == '7':
            borrow_book()
        elif choice == '8':
            return_book()
        elif choice == '9':
            print("Thank you for using Zenvora AI Library. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-9.")

if __name__ == "__main__":
    main()