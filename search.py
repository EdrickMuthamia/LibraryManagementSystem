# search.py
# Module: Search Algorithms
# Implements Linear Search to find books by ID or title.
#
# Algorithm: Linear Search
# -------------------------
# Pseudocode:
#   FOR each book IN books:
#       IF book["field"] MATCHES query:
#           RETURN book
#   RETURN None
#
# Time Complexity:
#   Best Case    : O(1)  — match found at first position
#   Average Case : O(n)
#   Worst Case   : O(n)  — match at last position or not found
#
# Space Complexity: O(1) — no additional data structures used


def linear_search_by_id(books: list, book_id: str) -> dict | None:
    """
    Search for a book by its unique ID using Linear Search.

    Parameters
    ----------
    books    : list  — list of book dictionaries
    book_id  : str   — the ID to search for (case-insensitive)

    Returns
    -------
    dict | None  — the matching book dictionary, or None if not found
    """
    for book in books:
        if book["id"].lower() == book_id.strip().lower():
            return book
    return None


def linear_search_by_title(books: list, title: str) -> list:
    """
    Search for books whose title contains the query string (partial match).

    Parameters
    ----------
    books : list — list of book dictionaries
    title : str  — the title keyword to search for (case-insensitive)

    Returns
    -------
    list — list of matching book dictionaries (may be empty)
    """
    query = title.strip().lower()
    return [book for book in books if query in book["title"].lower()]
