# main.py

from library import add_book, view_books, search_book, delete_book
from utils import get_non_empty_input

def show_menu():
    print("\n📚 Library Management System")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Exit")

def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            title = get_non_empty_input("Enter book title: ")
            author = get_non_empty_input("Enter author name: ")
            add_book(title, author)
            print("✅ Book added successfully!")

        elif choice == "2":
            books = view_books()
            if not books:
                print("📭 No books found.")
            else:
                for i, book in enumerate(books, start=1):
                    print(f"{i}. {book['title']} by {book['author']}")

        elif choice == "3":
            title = get_non_empty_input("Enter title to search: ")
            book = search_book(title)
            if book:
                print(f"🔍 Found: {book['title']} by {book['author']}")
            else:
                print("❌ Book not found.")

        elif choice == "4":
            title = get_non_empty_input("Enter title to delete: ")
            if delete_book(title):
                print("🗑️ Book deleted.")
            else:
                print("❌ Book not found.")

        elif choice == "5":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
