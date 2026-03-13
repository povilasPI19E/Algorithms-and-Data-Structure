"""
Merge Sort Algorithm
--------------------
Time Complexity:
    Best:    O(n log n)
    Average: O(n log n)
    Worst:   O(n log n)
Space Complexity: O(n)

How it works:
    A divide-and-conquer algorithm. It divides the input array into two halves,
    recursively sorts each half, and then merges the two sorted halves back together.
"""


def merge_sort(arr):
    """Sort a list in ascending order using the Merge Sort algorithm."""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    """Merge two sorted lists into a single sorted list."""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


if __name__ == "__main__":
    sample = [38, 27, 43, 3, 9, 82, 10]
    print("Original:", sample)
    sorted_arr = merge_sort(sample)
    print("Sorted:  ", sorted_arr)
