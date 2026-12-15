"""Core sorting implementations evaluated in the benchmark suite.

Each function accepts an input sequence and returns a newly allocated sorted list
without mutating the original input, matching the behavior of Python's sorted().
"""
import random


def insertion_sort(seq):
    items = list(seq)
    for idx in range(1, len(items)):
        current = items[idx]
        pos = idx - 1
        while pos >= 0 and items[pos] > current:
            items[pos + 1] = items[pos]
            pos -= 1
        items[pos + 1] = current
    return items


def merge_sort(seq):
    """Recursive top-down merge sort preserving relative order of equal elements."""
    items = list(seq)
    length = len(items)
    if length <= 1:
        return items

    mid_idx = length // 2
    left_half = merge_sort(items[:mid_idx])
    right_half = merge_sort(items[mid_idx:])

    merged = []
    l_ptr = r_ptr = 0
    while l_ptr < len(left_half) and r_ptr < len(right_half):
        if left_half[l_ptr] <= right_half[r_ptr]:
            merged.append(left_half[l_ptr])
            l_ptr += 1
        else:
            merged.append(right_half[r_ptr])
            r_ptr += 1

    merged.extend(left_half[l_ptr:])
    merged.extend(right_half[r_ptr:])
    return merged


def _lomuto_partition(arr, low, high):
    """Partitions subarray using the rightmost element as the pivot."""
    pivot_val = arr[high]
    store_idx = low - 1
    for scan_idx in range(low, high):
        if arr[scan_idx] <= pivot_val:
            store_idx += 1
            arr[store_idx], arr[scan_idx] = arr[scan_idx], arr[store_idx]
    arr[store_idx + 1], arr[high] = arr[high], arr[store_idx + 1]
    return store_idx + 1


def quick_sort(seq):
    """Iterative Quicksort using the last element as pivot.
    An explicit stack avoids Python's recursion depth limit on worst-case inputs."""
    items = list(seq)
    if len(items) <= 1:
        return items

    bounds_stack = [(0, len(items) - 1)]
    while bounds_stack:
        low, high = bounds_stack.pop()
        if low < high:
            pivot_pos = _lomuto_partition(items, low, high)
            bounds_stack.append((low, pivot_pos - 1))
            bounds_stack.append((pivot_pos + 1, high))
    return items


def quick_sort_random(seq):
    """Iterative Quicksort with randomized pivot selection to prevent O(n^2) splits."""
    items = list(seq)
    if len(items) <= 1:
        return items

    bounds_stack = [(0, len(items) - 1)]
    while bounds_stack:
        low, high = bounds_stack.pop()
        if low < high:
            rand_idx = random.randint(low, high)
            items[rand_idx], items[high] = items[high], items[rand_idx]
            pivot_pos = _lomuto_partition(items, low, high)
            bounds_stack.append((low, pivot_pos - 1))
            bounds_stack.append((pivot_pos + 1, high))
    return items


def python_sorted(seq):
    """Wrapper around Python's native Timsort implementation."""
    return sorted(seq)


ALGORITHMS = {
    "insertion": insertion_sort,
    "merge": merge_sort,
    "quick (last pivot)": quick_sort,
    "quick (random pivot)": quick_sort_random,
    "python sorted()": python_sorted,
}
