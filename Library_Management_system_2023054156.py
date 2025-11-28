import json
import os

STORAGE_FILE = "library_data.json"

# -------------------------------------------------------
# Initialize storage
# -------------------------------------------------------
def initialize_storage():
    if not os.path.exists(STORAGE_FILE):
        with open(STORAGE_FILE, "w") as file:
            json.dump([], file)

# -------------------------------------------------------
# Load all books
# -------------------------------------------------------
def load_books():
    with open(STORAGE_FILE, "r") as file:
        return json.load(file)

# -------------------------------------------------------
# Save books
# -------------------------------------------------------
def save_books(books):
    with open(STORAGE_FILE, "w") as file:
        json.dump(books, file, indent=4)

# -------------------------------------------------------
# Add a book
# -------------------------------------------------------
def add_book(book_id, title, author, year):
    books = load_books()

    new_book = {
        "id": book_id,
        "title": title,
        "author": author,
        "year": year,
        "status": "Available",
        "borrower": ""
    }

    books.append(new_book)
    save_books(books)

# -------------------------------------------------------
# View all books
# -------------------------------------------------------
def view_all_books():
    return load_books()

# -------------------------------------------------------
# Search book by ID or Title
# -------------------------------------------------------
def search_book(keyword):
    books = load_books()
    for book in books:
        if book["id"] == keyword or book["title"].lower() == keyword.lower():
            return book
    return None

# -------------------------------------------------------
# Borrow book
# -------------------------------------------------------
def borrow_book(keyword, borrower):
    books = load_books()
    for book in books:
        if book["id"] == keyword or book["title"].lower() == keyword.lower():
            if book["status"] == "Borrowed":
                return "Book is already borrowed."
            book["status"] = "Borrowed"
            book["borrower"] = borrower
            save_books(books)
            return "Book borrowed successfully."
    return "Book not found."

# -------------------------------------------------------
# Return book
# -------------------------------------------------------
def return_book(keyword):
    books = load_books()
    for book in books:
        if book["id"] == keyword or book["title"].lower() == keyword.lower():
            if book["status"] == "Available":
                return "Book is not borrowed."
            book["status"] = "Available"
            book["borrower"] = ""
            save_books(books)
            return "Book returned successfully."
    return "Book not found."

# -------------------------------------------------------
# Delete book
# -------------------------------------------------------
def delete_book(keyword):
    books = load_books()
    updated_books = []

    found = False
    for book in books:
        if book["id"] == keyword or book["title"].lower() == keyword.lower():
            found = True
        else:
            updated_books.append(book)

    if not found:
        return "Book not found."

    save_books(updated_books)
    return "Book deleted successfully."

# -------------------------------------------------------
# MAIN PROGRAM (MENU)
# -------------------------------------------------------
initialize_storage()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View All Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        year = input("Enter Year: ")

        add_book(book_id, title, author, year)
        print("Book added successfully.")

    elif choice == "2":
        books = view_all_books()
        if not books:
            print("No books found.")
        else:
            for b in books:
                print(b)

    elif choice == "3":
        keyword = input("Enter Book ID or Title: ")
        result = search_book(keyword)
        print(result if result else "Book not found.")

    elif choice == "4":
        keyword = input("Enter Book ID or Title to borrow: ")
        borrower = input("Enter borrower name: ")
        print(borrow_book(keyword, borrower))

    elif choice == "5":
        keyword = input("Enter Book ID or Title to return: ")
        print(return_book(keyword))

    elif choice == "6":
        keyword = input("Enter Book ID or Title to delete: ")
        print(delete_book(keyword))

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Try again.")
