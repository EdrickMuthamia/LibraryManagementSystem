# Library Management System

**Student:** Edrick Muthamia  
**Admission Number:** 26ZAD200706  
**Course:** Data Structures and Algorithms — CAT  
**Language:** Python 3  

---

## Project Overview

A menu-driven command-line Library Management System that demonstrates the practical application of core data structures (lists and dictionaries) and algorithms (Linear Search and Bubble Sort) to solve a real-world library management problem.

---

## Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | Add Book | Add a new book with ID, title, author, genre, and year |
| 2 | View All Books | Display all books stored in the library |
| 3 | Search Book | Find a book by exact ID or partial title keyword |
| 4 | Update Book | Modify details of an existing book |
| 5 | Delete Book | Remove a book from the library |
| 6 | Borrow Book | Mark a book as borrowed |
| 7 | Return Book | Mark a borrowed book as returned |
| 8 | Sort Books | Display books sorted alphabetically using Bubble Sort |
| 9 | Exit | Quit the application |

---

## Technologies Used

- **Language:** Python 3.10+
- **Data Storage:** JSON (`books.json`)
- **Data Structures:** Python `list` and `dict`
- **Algorithms:** Linear Search, Bubble Sort
- **Modules:** `json`, `os` (standard library only — no external dependencies)

---

## Folder Structure

```
LibraryManagementSystem/
├── main.py          # Entry point — menu-driven interface
├── library.py       # Core CRUD, borrow, return, and sort operations
├── search.py        # Linear Search (by ID and by title)
├── sort.py          # Bubble Sort (alphabetical by title)
├── books.json       # Persistent JSON data store
└── README.md        # Project documentation
```

---

## Installation

No external packages are required. Only Python 3.10 or later is needed.

1. Ensure Python 3 is installed:
   ```bash
   python --version
   ```

2. Clone or download the project folder to your machine.

---

## How to Run

Navigate to the project directory and run:

```bash
python main.py
```

---

## Example Output

```
  Welcome to the Library Management System!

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

  Enter your choice (1-9): 2

  --- All Books (3 total) ---
  ========================================
  ID     : B001
  Title  : Introduction to Algorithms
  Author : Thomas H. Cormen
  Genre  : Computer Science
  Year   : 2022
  Status : Available
  --------------------------------------
  ID     : B002
  Title  : Clean Code
  Author : Robert C. Martin
  Genre  : Software Engineering
  Year   : 2021
  Status : Available
  --------------------------------------
```

---

## Algorithms

### Linear Search
- Iterates through each book one by one until a match is found.
- **Time Complexity:** O(n) worst case | O(1) best case
- **Space Complexity:** O(1)

### Bubble Sort
- Repeatedly compares adjacent book titles and swaps them if out of order.
- Includes an early-exit optimisation for already-sorted lists.
- **Time Complexity:** O(n²) worst/average | O(n) best case
- **Space Complexity:** O(1)

---

## Data Structures

### List
Used to store the collection of all book records.

### Dictionary
Each book is represented as a Python dictionary:
```python
{
  "id": "B001",
  "title": "Introduction to Algorithms",
  "author": "Thomas H. Cormen",
  "genre": "Computer Science",
  "year": 2022,
  "available": True
}
```

---

## License

This project is submitted as academic coursework for the Data Structures and Algorithms CAT.  
© 2025 Edrick Muthamia — All rights reserved.
