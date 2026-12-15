import os
import random
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sorts import ALGORITHMS, merge_sort


class TestSortingImplementations(unittest.TestCase):
    def verify_all_algorithms(self, dataset):
        expected_result = sorted(dataset)
        for alg_name, sort_fn in ALGORITHMS.items():
            with self.subTest(algorithm=alg_name, size=len(dataset)):
                snapshot = list(dataset)
                self.assertEqual(sort_fn(dataset), expected_result)
                self.assertEqual(dataset, snapshot, "Original list must remain unmodified")

    def test_empty_list(self):
        self.verify_all_algorithms([])

    def test_single_item(self):
        self.verify_all_algorithms([99])

    def test_pair_elements(self):
        self.verify_all_algorithms([8, 3])
        self.verify_all_algorithms([3, 8])

    def test_duplicate_values(self):
        self.verify_all_algorithms([4, 2, 4, 2, 4, 9, 9, 1])
        self.verify_all_algorithms([12] * 45)

    def test_negative_values(self):
        self.verify_all_algorithms([5, -3, 0, -11, 4, -3])

    def test_already_sorted(self):
        self.verify_all_algorithms(list(range(250)))

    def test_reverse_sorted(self):
        self.verify_all_algorithms(list(range(250, 0, -1)))

    def test_randomized_batches(self):
        rng = random.Random(42)
        for length in (5, 15, 64, 320):
            for _ in range(10):
                sample = [rng.randint(-100, 100) for _ in range(length)]
                self.verify_all_algorithms(sample)

    def test_sample_sequences(self):
        self.verify_all_algorithms([9, 4, 7, 1, 6, 3])
        self.verify_all_algorithms([3, 8, 2, 5, 1, 4, 7, 6])

    def test_merge_sort_stability(self):
        class Record:
            def __init__(self, val, label):
                self.val = val
                self.label = label

            def __le__(self, other):
                return self.val <= other.val

            def __gt__(self, other):
                return self.val > other.val

        records = [Record(2, "first"), Record(1, "second"), Record(2, "third"), Record(1, "fourth")]
        sorted_records = merge_sort(records)
        self.assertEqual([r.label for r in sorted_records], ["second", "fourth", "first", "third"])


if __name__ == "__main__":
    unittest.main()
