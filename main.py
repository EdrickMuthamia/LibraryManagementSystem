# main.py
# Entry Point: Library Management System
# Student : Edrick Muthamia  |  Admission: 26ZAD200706
# Course  : Data Structures and Algorithms CAT
# Language: Python 3

from library import (
    add_book,
    view_all_books,
    search_book,
    update_book,
    delete_book,
    borrow_book,
    return_book,
    sort_books,
)

MENU = """
  ╔══════════════════════════════════════════╗
  ║      LIBRARY MANAGEMENT SYSTEM          ║
  ║      Edrick Muthamia | 26ZAD200706      ║
  ╠══════════════════════════════════════════╣
  ║  [1] Add Book                           ║
  ║  [2] View All Books                     ║
  ║  [3] Search Book by ID or Title         ║
  ║  [4] Update Book Details                ║
  ║  [5] Delete Book                        ║
  ║  [6] Borrow Book                        ║
  ║  [7] Return Book                        ║
  ║  [8] Sort Books Alphabetically          ║
  ║  [9] Exit                               ║
  ╚══════════════════════════════════════════╝
"""

ACTIONS = {
    "1": add_book,
    "2": view_all_books,
    "3": search_book,
    "4": update_book,
    "5": delete_book,
    "6": borrow_book,
    "7": return_book,
    "8": sort_books,
}


def main() -> None:
    """Run the main menu loop until the user chooses to exit."""
    print("\n  Welcome to the Library Management System!")

    while True:
        print(MENU)
        choice = input("  Enter your choice (1-9): ").strip()

        if choice == "9":
            print("\n  Goodbye! Thank you for using the Library Management System.\n")
            break

        action = ACTIONS.get(choice)
        if action:
            try:
                action()
            except KeyboardInterrupt:
                print("\n  [!] Operation cancelled.")
            except Exception as e:
                print(f"  [!] An unexpected error occurred: {e}")
        else:
            print("  [!] Invalid choice. Please enter a number between 1 and 9.")


if __name__ == "__main__":
    main()
