"""
Selection Sort Algorithm
------------------------
Time Complexity:
    Best:    O(n^2)
    Average: O(n^2)
    Worst:   O(n^2)
Space Complexity: O(1)

How it works:
    Divides the input list into a sorted and an unsorted region. It repeatedly
    selects the smallest (or largest) element from the unsorted region and moves
    it to the end of the sorted region.
"""


def selection_sort(arr):
    """Sort a list in ascending order using the Selection Sort algorithm."""
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


if __name__ == "__main__":
    sample = [64, 25, 12, 22, 11]
    print("Original:", sample)
    sorted_arr = selection_sort(sample)
    print("Sorted:  ", sorted_arr)
