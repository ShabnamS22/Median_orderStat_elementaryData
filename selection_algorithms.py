"""
Selection Algorithms Implementation
-----------------------------------
1. Randomized Quickselect
2. Deterministic Median of Medians

Both algorithms find the k-th smallest element in an array.
"""

import random


def randomized_partition(arr, left, right):
    """
    Randomized partition similar to QuickSort partition.
    A random pivot is selected and elements are rearranged.
    """

    pivot_index = random.randint(left, right)
    arr[right], arr[pivot_index] = arr[pivot_index], arr[right]

    pivot = arr[right]
    i = left

    for j in range(left, right):
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1

    arr[i], arr[right] = arr[right], arr[i]

    return i


def randomized_quickselect(arr, left, right, k):
    """
    Randomized Quickselect algorithm.

    Expected Time Complexity: O(n)

    Parameters
    ----------
    arr : list
    left : starting index
    right : ending index
    k : index of smallest element (0-based)

    Returns
    -------
    k-th smallest element
    """

    if left == right:
        return arr[left]

    pivot_index = randomized_partition(arr, left, right)

    if k == pivot_index:
        return arr[k]

    elif k < pivot_index:
        return randomized_quickselect(arr, left, pivot_index - 1, k)

    else:
        return randomized_quickselect(arr, pivot_index + 1, right, k)
    
def insertion_sort(arr):
    """Simple insertion sort for small lists."""
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


def median_of_medians(arr, k):
    """
    Deterministic selection algorithm.

    Worst-case Time Complexity: O(n)
    """

    if len(arr) <= 5:
        arr = insertion_sort(arr)
        return arr[k]

    # Divide array into groups of 5
    groups = [arr[i:i + 5] for i in range(0, len(arr), 5)]

    medians = []

    for group in groups:
        sorted_group = insertion_sort(group)
        medians.append(sorted_group[len(group)//2])

    # Recursively find pivot
    pivot = median_of_medians(medians, len(medians)//2)

    # Partition into three parts
    lows = [x for x in arr if x < pivot]
    highs = [x for x in arr if x > pivot]
    pivots = [x for x in arr if x == pivot]

    if k < len(lows):
        return median_of_medians(lows, k)

    elif k < len(lows) + len(pivots):
        return pivot

    else:
        return median_of_medians(highs, k - len(lows) - len(pivots))