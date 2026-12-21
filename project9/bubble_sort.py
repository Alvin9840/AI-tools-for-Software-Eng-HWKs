# bubble_sort.py
"""
Implementation of the bubble sort algorithm in Python.

The module provides a single function `bubble_sort` that sorts a list in place
and returns the sorted list for convenience.  A simple `__main__` block is
included so the script can be run directly to see a demonstration.
"""

def bubble_sort(arr):
    """Sort *arr* in ascending order using the bubble sort algorithm.

    The function modifies the input list *arr* in place and also returns the
    list so it can be used fluently.  Bubble sort repeatedly steps through the
    list, compares adjacent elements and swaps them if they are in the wrong
    order.  After each pass, the largest unsorted element "bubbles" to its final
    position at the end of the list.

    Args:
        arr (list): A mutable sequence of comparable items.

    Returns:
        list: The same list object, now sorted.
    """
    n = len(arr)
    # Traverse through all array elements
    for i in range(n):
        # Track if any swap happens; if not, the list is already sorted
        swapped = False
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap if the element found is greater than the next element
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # If no two elements were swapped by inner loop, break
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    # Simple demonstration
    sample = [64, 34, 25, 12, 22, 11, 90]
    print("Original list:", sample)
    sorted_list = bubble_sort(sample)
    print("Sorted list:", sorted_list)
