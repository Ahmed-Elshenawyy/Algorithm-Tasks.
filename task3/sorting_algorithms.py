"""Heap Sort, Merge Sort, and Quicksort implementations with comparison-counting variants.

All heap operations use 0-based indexing:
    PARENT(i) = (i - 1) // 2,  LEFT(i) = 2i + 1,  RIGHT(i) = 2i + 2
Each function accepts a sequence and returns a newly allocated sorted list.
"""


# ----------------------------------------------------------------- Heap Sort
def sift_down_max(arr, root, size):
    """Restore the max-heap invariant for the subtree rooted at index `root`."""
    while True:
        left_child = 2 * root + 1
        right_child = left_child + 1
        largest = root

        if left_child < size and arr[left_child] > arr[largest]:
            largest = left_child
        if right_child < size and arr[right_child] > arr[largest]:
            largest = right_child
        if largest == root:
            return

        arr[root], arr[largest] = arr[largest], arr[root]
        root = largest


def build_max_heap(arr):
    """Transform an unordered list into a max-heap in-place in O(n) time."""
    length = len(arr)
    for idx in range(length // 2 - 1, -1, -1):
        sift_down_max(arr, idx, length)


def heap_sort(seq):
    items = list(seq)
    length = len(items)
    build_max_heap(items)
    for end_idx in range(length - 1, 0, -1):
        items[0], items[end_idx] = items[end_idx], items[0]
        sift_down_max(items, 0, end_idx)
    return items


# ---------------------------------------------------------------- Merge Sort
def merge_sort(seq):
    items = list(seq)
    if len(items) <= 1:
        return items

    mid = len(items) // 2
    left_part = merge_sort(items[:mid])
    right_part = merge_sort(items[mid:])

    merged = []
    i = j = 0
    while i < len(left_part) and j < len(right_part):
        if left_part[i] <= right_part[j]:
            merged.append(left_part[i])
            i += 1
        else:
            merged.append(right_part[j])
            j += 1

    merged.extend(left_part[i:])
    merged.extend(right_part[j:])
    return merged


# ----------------------------------------------------------------- Quicksort
def _lomuto_partition(arr, low, high):
    pivot_val = arr[high]
    store_idx = low - 1
    for scan_idx in range(low, high):
        if arr[scan_idx] <= pivot_val:
            store_idx += 1
            arr[store_idx], arr[scan_idx] = arr[scan_idx], arr[store_idx]
    arr[store_idx + 1], arr[high] = arr[high], arr[store_idx + 1]
    return store_idx + 1


def quick_sort(seq):
    items = list(seq)
    if len(items) <= 1:
        return items

    stack = [(0, len(items) - 1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            pivot_idx = _lomuto_partition(items, low, high)
            stack.append((low, pivot_idx - 1))
            stack.append((pivot_idx + 1, high))
    return items


def python_sorted(seq):
    return sorted(seq)


# ------------------------------------------------- Instrumented Variants
def heap_sort_counted(seq):
    items = list(seq)
    length = len(items)
    comparisons = 0

    def heapify(root, size):
        nonlocal comparisons
        while True:
            left_child = 2 * root + 1
            right_child = left_child + 1
            largest = root

            if left_child < size:
                comparisons += 1
                if items[left_child] > items[largest]:
                    largest = left_child
            if right_child < size:
                comparisons += 1
                if items[right_child] > items[largest]:
                    largest = right_child
            if largest == root:
                return

            items[root], items[largest] = items[largest], items[root]
            root = largest

    for idx in range(length // 2 - 1, -1, -1):
        heapify(idx, length)
    for end_idx in range(length - 1, 0, -1):
        items[0], items[end_idx] = items[end_idx], items[0]
        heapify(0, end_idx)
    return items, comparisons


def merge_sort_counted(seq):
    comparisons = 0

    def recursive_merge(sublist):
        nonlocal comparisons
        if len(sublist) <= 1:
            return list(sublist)

        mid = len(sublist) // 2
        left_part = recursive_merge(sublist[:mid])
        right_part = recursive_merge(sublist[mid:])

        merged = []
        i = j = 0
        while i < len(left_part) and j < len(right_part):
            comparisons += 1
            if left_part[i] <= right_part[j]:
                merged.append(left_part[i])
                i += 1
            else:
                merged.append(right_part[j])
                j += 1

        merged.extend(left_part[i:])
        merged.extend(right_part[j:])
        return merged

    return recursive_merge(list(seq)), comparisons


def quick_sort_counted(seq):
    items = list(seq)
    comparisons = 0
    if len(items) <= 1:
        return items, comparisons

    stack = [(0, len(items) - 1)]
    while stack:
        low, high = stack.pop()
        if low < high:
            pivot_val = items[high]
            store_idx = low - 1
            for scan_idx in range(low, high):
                comparisons += 1
                if items[scan_idx] <= pivot_val:
                    store_idx += 1
                    items[store_idx], items[scan_idx] = items[scan_idx], items[store_idx]
            items[store_idx + 1], items[high] = items[high], items[store_idx + 1]
            pivot_idx = store_idx + 1
            stack.append((low, pivot_idx - 1))
            stack.append((pivot_idx + 1, high))
    return items, comparisons


ALGORITHMS = {"heap": heap_sort, "merge": merge_sort, "quick": quick_sort}
COUNTED = {"heap": heap_sort_counted, "merge": merge_sort_counted, "quick": quick_sort_counted}
