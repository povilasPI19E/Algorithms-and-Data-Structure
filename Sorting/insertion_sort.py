"""
Insertion Sort Algorithm
------------------------
Time Complexity:
    Best:    O(n)    - already sorted
    Average: O(n^2)
    Worst:   O(n^2)
Space Complexity: O(1)

How it works:
    Builds the final sorted array one item at a time. It picks each element
    and inserts it into its correct position among the already-sorted elements
    to its left.
"""


def insertion_sort(arr):
    """Sort a list in ascending order using the Insertion Sort algorithm."""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


if __name__ == "__main__":
    sample = [12, 11, 13, 5, 6]
    print("Original:", sample)
    sorted_arr = insertion_sort(sample)
    print("Sorted:  ", sorted_arr)
