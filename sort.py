# sort.py
# Module: Sorting Algorithm
# Implements Bubble Sort to sort books alphabetically by title.
#
# Algorithm: Bubble Sort
# -----------------------
# Pseudocode:
#   FOR i FROM 0 TO n-1:
#       FOR j FROM 0 TO n-i-2:
#           IF books[j]["title"] > books[j+1]["title"]:
#               SWAP books[j] AND books[j+1]
#
# Time Complexity:
#   Best Case    : O(n)      — already sorted (with early-exit optimisation)
#   Average Case : O(n²)
#   Worst Case   : O(n²)
#
# Space Complexity: O(1)     — in-place sorting, no extra memory needed


def bubble_sort(books: list) -> list:
    """
    Sort a list of book dictionaries alphabetically by title
    using the Bubble Sort algorithm.

    Parameters
    ----------
    books : list
        List of book dictionaries, each containing at least a "title" key.

    Returns
    -------
    list
        A new list of books sorted in ascending alphabetical order by title.
    """
    # Work on a shallow copy so the original list is not mutated
    sorted_books = books[:]
    n = len(sorted_books)

    for i in range(n):
        swapped = False  # Early-exit flag (best-case optimisation)

        for j in range(n - i - 1):
            # Compare adjacent titles (case-insensitive)
            if sorted_books[j]["title"].lower() > sorted_books[j + 1]["title"].lower():
                # Swap the two adjacent books
                sorted_books[j], sorted_books[j + 1] = sorted_books[j + 1], sorted_books[j]
                swapped = True

        # If no swap occurred in this pass, the list is already sorted
        if not swapped:
            break

    return sorted_books
