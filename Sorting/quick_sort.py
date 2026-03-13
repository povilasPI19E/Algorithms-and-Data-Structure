"""
Quick Sort Algorithm
--------------------
Time Complexity:
    Best:    O(n log n)
    Average: O(n log n)
    Worst:   O(n^2)   - occurs when the pivot is always the smallest/largest element
Space Complexity: O(log n) - due to recursion stack

How it works:
    A divide-and-conquer algorithm. It selects a pivot element and partitions
    the array around the pivot so that elements smaller than the pivot are on
    the left, and elements greater are on the right. It then recursively
    sorts the sub-arrays.
"""


def quick_sort(arr, low=0, high=None):
    """Sort a list in ascending order using the Quick Sort algorithm."""
    if high is None:
        high = len(arr) - 1
    if low < high:
        pivot_index = partition(arr, low, high)
        quick_sort(arr, low, pivot_index - 1)
        quick_sort(arr, pivot_index + 1, high)
    return arr


def partition(arr, low, high):
    """Partition the array and return the pivot index."""
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


if __name__ == "__main__":
    sample = [10, 7, 8, 9, 1, 5]
    print("Original:", sample)
    sorted_arr = quick_sort(sample)
    print("Sorted:  ", sorted_arr)
