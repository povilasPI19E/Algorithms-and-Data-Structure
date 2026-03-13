"""
Bubble Sort Algorithm
---------------------
Time Complexity:
    Best:    O(n)    - already sorted
    Average: O(n^2)
    Worst:   O(n^2)
Space Complexity: O(1)

How it works:
    Repeatedly steps through the list, compares adjacent elements and swaps
    them if they are in the wrong order. The largest element "bubbles up"
    to its correct position after each pass.
"""


def bubble_sort(arr):
    """Sort a list in ascending order using the Bubble Sort algorithm."""
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # If no two elements were swapped in the inner loop, the array is sorted
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    sample = [64, 34, 25, 12, 22, 11, 90]
    print("Original:", sample)
    sorted_arr = bubble_sort(sample)
    print("Sorted:  ", sorted_arr)
