import os
import random
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sorting_algorithms import (
    ALGORITHMS,
    COUNTED,
    build_max_heap,
    heap_sort,
    sift_down_max,
)


def verify_max_heap(arr):
    return all(arr[(i - 1) // 2] >= arr[i] for i in range(1, len(arr)))


class TestHeapMergeQuick(unittest.TestCase):
    def validate_dataset(self, dataset):
        expected = sorted(dataset)
        for name, fn in ALGORITHMS.items():
            with self.subTest(algorithm=name, size=len(dataset)):
                snapshot = list(dataset)
                self.assertEqual(fn(dataset), expected)
                self.assertEqual(dataset, snapshot, "Input array must not be mutated")
        for name, fn in COUNTED.items():
            with self.subTest(counted=name, size=len(dataset)):
                sorted_out, comp_count = fn(dataset)
                self.assertEqual(sorted_out, expected)
                self.assertGreaterEqual(comp_count, 0)

    def test_empty_input(self):
        self.validate_dataset([])

    def test_single_element(self):
        self.validate_dataset([15])

    def test_two_elements(self):
        self.validate_dataset([9, 2])
        self.validate_dataset([2, 9])

    def test_duplicate_keys(self):
        self.validate_dataset([6, 6, 1, 6, 1, 1, 12])
        self.validate_dataset([5] * 45)

    def test_negative_integers(self):
        self.validate_dataset([0, -8, 4, -8, 3, -2])

    def test_monotonic_inputs(self):
        self.validate_dataset(list(range(160)))
        self.validate_dataset(list(range(160, 0, -1)))

    def test_random_distributions(self):
        rng = random.Random(101)
        for length in (4, 12, 37, 220):
            for _ in range(10):
                self.validate_dataset([rng.randint(-40, 40) for _ in range(length)])

    def test_sample_array(self):
        self.validate_dataset([8, 3, 7, 1, 9, 4, 6, 2])

    def test_build_max_heap_invariant(self):
        rng = random.Random(202)
        for length in (1, 2, 9, 60, 350):
            sample = [rng.randint(0, 120) for _ in range(length)]
            build_max_heap(sample)
            self.assertTrue(verify_max_heap(sample))
            self.assertEqual(sample[0], max(sample))

    def test_sift_down_restores_root(self):
        broken_heap = [1, 14, 10, 8, 7, 9, 3]
        sift_down_max(broken_heap, 0, len(broken_heap))
        self.assertTrue(verify_max_heap(broken_heap))

    def test_heap_sort_instability(self):
        class TaggedKey:
            def __init__(self, key, origin_idx):
                self.key = key
                self.origin_idx = origin_idx

            def __gt__(self, other):
                return self.key > other.key

        elements = [TaggedKey(1, idx) for idx in range(8)]
        resulting_order = [item.origin_idx for item in heap_sort(elements)]
        self.assertNotEqual(resulting_order, list(range(8)))


if __name__ == "__main__":
    unittest.main()
