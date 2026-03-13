"""
Binary Search Algorithm
-----------------------
Time Complexity:
    Best:    O(1)      - element is the middle item
    Average: O(log n)
    Worst:   O(log n)
Space Complexity:
    Iterative: O(1)
    Recursive: O(log n) - due to recursion stack

Prerequisite: The input array MUST be sorted.

How it works:
    Repeatedly divides the search interval in half. If the target value is
    less than the middle element, the search continues in the left half;
    if greater, in the right half. This continues until the target is found
    or the interval is empty.
"""


def binary_search_iterative(arr, target):
    """
    Search for target in a sorted arr using iterative binary search.
    Returns the index of the target if found, or -1 if not found.
    """
    low, high = 0, len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


def binary_search_recursive(arr, target, low=0, high=None):
    """
    Search for target in a sorted arr using recursive binary search.
    Returns the index of the target if found, or -1 if not found.
    """
    if high is None:
        high = len(arr) - 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high)
    else:
        return binary_search_recursive(arr, target, low, mid - 1)


if __name__ == "__main__":
    sorted_data = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    target = 7

    idx_iter = binary_search_iterative(sorted_data, target)
    print(f"Iterative binary search for {target}: index = {idx_iter}")

    idx_rec = binary_search_recursive(sorted_data, target)
    print(f"Recursive binary search for {target}: index = {idx_rec}")

    missing = binary_search_iterative(sorted_data, 6)
    print(f"Binary search for 6 (not in list): index = {missing}")
