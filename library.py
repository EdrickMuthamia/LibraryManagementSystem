# library.py
# Module: Core Library Operations
# Handles all CRUD operations, borrowing, returning, and JSON persistence.

import json
import os

from search import linear_search_by_id, linear_search_by_title
from sort import bubble_sort

DATA_FILE = os.path.join(os.path.dirname(__file__), "books.json")

# ──────────────────────────────────────────────
# JSON Persistence
# ──────────────────────────────────────────────

def load_books() -> list:
    """Load books from the JSON file. Returns an empty list if file is missing."""
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_books(books: list) -> None:
    """Persist the current book list to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(books, f, indent=2)


# ──────────────────────────────────────────────
# Display Helper
# ──────────────────────────────────────────────

def _print_book(book: dict) -> None:
    status = "Available" if book["available"] else "Borrowed"
    print(f"  ID     : {book['id']}")
    print(f"  Title  : {book['title']}")
    print(f"  Author : {book['author']}")
    print(f"  Genre  : {book['genre']}")
    print(f"  Year   : {book['year']}")
    print(f"  Status : {status}")
    print("  " + "-" * 38)


def _print_books(books: list) -> None:
    if not books:
        print("  [!] No books found.")
        return
    print("  " + "=" * 40)
    for book in books:
        _print_book(book)


# ──────────────────────────────────────────────
# 1. Add Book
# ──────────────────────────────────────────────

def add_book() -> None:
    """Prompt the user for book details and add a new book to the library."""
    books = load_books()

    print("\n  --- Add New Book ---")
    book_id = input("  Enter Book ID (e.g. B004): ").strip().upper()

    # Validate unique ID
    if linear_search_by_id(books, book_id):
        print(f"  [!] A book with ID '{book_id}' already exists.")
        return

    title = input("  Enter Title       : ").strip()
    author = input("  Enter Author      : ").strip()
    genre = input("  Enter Genre       : ").strip()

    while True:
        year_input = input("  Enter Year        : ").strip()
        if year_input.isdigit() and 1000 <= int(year_input) <= 2100:
            year = int(year_input)
            break
        print("  [!] Please enter a valid 4-digit year.")

    if not all([book_id, title, author, genre]):
        print("  [!] All fields are required. Book not added.")
        return

    new_book = {
        "id": book_id,
        "title": title,
        "author": author,
        "genre": genre,
        "year": year,
        "available": True,
    }

    books.append(new_book)
    save_books(books)
    print(f"  [✓] Book '{title}' added successfully.")


# ──────────────────────────────────────────────
# 2. View All Books
# ──────────────────────────────────────────────

def view_all_books() -> None:
    """Display all books currently stored in the library."""
    books = load_books()
    print(f"\n  --- All Books ({len(books)} total) ---")
    _print_books(books)


# ──────────────────────────────────────────────
# 3. Search Book
# ──────────────────────────────────────────────

def search_book() -> None:
    """Search for a book by ID or by title keyword."""
    books = load_books()
    print("\n  --- Search Book ---")
    print("  [1] Search by ID")
    print("  [2] Search by Title")
    choice = input("  Select option: ").strip()

    if choice == "1":
        book_id = input("  Enter Book ID: ").strip()
        result = linear_search_by_id(books, book_id)
        if result:
            print("\n  Book Found:")
            _print_book(result)
        else:
            print(f"  [!] No book found with ID '{book_id}'.")

    elif choice == "2":
        title = input("  Enter Title keyword: ").strip()
        results = linear_search_by_title(books, title)
        print(f"\n  {len(results)} result(s) found:")
        _print_books(results)

    else:
        print("  [!] Invalid option.")


# ──────────────────────────────────────────────
# 4. Update Book
# ──────────────────────────────────────────────

def update_book() -> None:
    """Update the details of an existing book identified by its ID."""
    books = load_books()
    print("\n  --- Update Book ---")
    book_id = input("  Enter Book ID to update: ").strip().upper()
    book = linear_search_by_id(books, book_id)

    if not book:
        print(f"  [!] No book found with ID '{book_id}'.")
        return

    print("  Leave a field blank to keep the current value.")
    new_title = input(f"  Title  [{book['title']}]: ").strip()
    new_author = input(f"  Author [{book['author']}]: ").strip()
    new_genre = input(f"  Genre  [{book['genre']}]: ").strip()
    new_year = input(f"  Year   [{book['year']}]: ").strip()

    if new_title:
        book["title"] = new_title
    if new_author:
        book["author"] = new_author
    if new_genre:
        book["genre"] = new_genre
    if new_year:
        if new_year.isdigit() and 1000 <= int(new_year) <= 2100:
            book["year"] = int(new_year)
        else:
            print("  [!] Invalid year — year not updated.")

    save_books(books)
    print("  [✓] Book updated successfully.")


# ──────────────────────────────────────────────
# 5. Delete Book
# ──────────────────────────────────────────────

def delete_book() -> None:
    """Remove a book from the library by its ID."""
    books = load_books()
    print("\n  --- Delete Book ---")
    book_id = input("  Enter Book ID to delete: ").strip().upper()
    book = linear_search_by_id(books, book_id)

    if not book:
        print(f"  [!] No book found with ID '{book_id}'.")
        return

    confirm = input(f"  Delete '{book['title']}'? (yes/no): ").strip().lower()
    if confirm == "yes":
        books.remove(book)
        save_books(books)
        print("  [✓] Book deleted successfully.")
    else:
        print("  [!] Deletion cancelled.")


# ──────────────────────────────────────────────
# 6. Borrow Book
# ──────────────────────────────────────────────

def borrow_book() -> None:
    """Mark a book as borrowed if it is currently available."""
    books = load_books()
    print("\n  --- Borrow Book ---")
    book_id = input("  Enter Book ID to borrow: ").strip().upper()
    book = linear_search_by_id(books, book_id)

    if not book:
        print(f"  [!] No book found with ID '{book_id}'.")
        return

    if not book["available"]:
        print(f"  [!] '{book['title']}' is currently borrowed. Please check back later.")
        return

    book["available"] = False
    save_books(books)
    print(f"  [✓] You have successfully borrowed '{book['title']}'.")


# ──────────────────────────────────────────────
# 7. Return Book
# ──────────────────────────────────────────────

def return_book() -> None:
    """Mark a borrowed book as returned and available."""
    books = load_books()
    print("\n  --- Return Book ---")
    book_id = input("  Enter Book ID to return: ").strip().upper()
    book = linear_search_by_id(books, book_id)

    if not book:
        print(f"  [!] No book found with ID '{book_id}'.")
        return

    if book["available"]:
        print(f"  [!] '{book['title']}' was not marked as borrowed.")
        return

    book["available"] = True
    save_books(books)
    print(f"  [✓] '{book['title']}' has been returned successfully.")


# ──────────────────────────────────────────────
# 8. Sort Books Alphabetically
# ──────────────────────────────────────────────

def sort_books() -> None:
    """Display all books sorted alphabetically by title using Bubble Sort."""
    books = load_books()
    print("\n  --- Books Sorted Alphabetically (Bubble Sort) ---")
    sorted_books = bubble_sort(books)
    _print_books(sorted_books)
