"""
Linear Search Algorithm
-----------------------
Time Complexity:
    Best:    O(1)   - element is the first item
    Average: O(n)
    Worst:   O(n)   - element is last or not present
Space Complexity: O(1)

How it works:
    Sequentially checks each element of the list until the target is found
    or the end of the list is reached.
"""


def linear_search(arr, target):
    """
    Search for target in arr using linear search.
    Returns the index of the target if found, or -1 if not found.
    """
    for i, value in enumerate(arr):
        if value == target:
            return i
    return -1


def linear_search_all(arr, target):
    """
    Return a list of all indices where target appears in arr.
    Returns an empty list if target is not found.
    """
    return [i for i, value in enumerate(arr) if value == target]


if __name__ == "__main__":
    data = [4, 2, 7, 1, 9, 3, 7, 5]
    target = 7

    index = linear_search(data, target)
    print(f"First occurrence of {target} is at index: {index}")

    all_indices = linear_search_all(data, target)
    print(f"All occurrences of {target} are at indices: {all_indices}")

    missing = linear_search(data, 99)
    print(f"Search for 99: index = {missing}")
