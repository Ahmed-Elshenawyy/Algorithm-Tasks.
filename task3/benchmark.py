"""Benchmark execution time and comparison counts in Python on random datasets."""
import argparse
import csv
import gc
import math
import os
import random
import statistics
import time

from sorts import ALGORITHMS, COUNTED, python_sorted

FULL_SIZES = [1_000, 2_000, 5_000, 10_000, 20_000, 50_000, 100_000, 200_000, 500_000, 1_000_000]
QUICK_SIZES = [1_000, 5_000]
RANDOM_SEED = 314


def get_repeats(size):
    if size <= 10_000:
        return 5
    if size <= 100_000:
        return 3
    return 2 if size <= 500_000 else 1


def main():
    parser = argparse.ArgumentParser(description="Benchmark Heap, Merge, and Quick Sort.")
    parser.add_argument("--quick", action="store_true", help="Run fast check on small inputs")
    parser.add_argument("--outdir", default="results", help="Directory for CSV outputs")
    args = parser.parse_args()

    sizes = QUICK_SIZES if args.quick else FULL_SIZES
    os.makedirs(args.outdir, exist_ok=True)

    time_records, count_records = [], []
    all_sorts = dict(ALGORITHMS)
    all_sorts["python sorted()"] = python_sorted

    for size in sizes:
        rng = random.Random(RANDOM_SEED + size)
        dataset = [rng.randint(0, 10 * size) for _ in range(size)]
        assert len(set(dataset)) > size // 2, "Dataset must contain mostly distinct keys"

        for alg_name, sort_fn in all_sorts.items():
            durations = []
            for _ in range(get_repeats(size)):
                gc.collect()
                t_start = time.perf_counter()
                sort_fn(dataset)
                durations.append(time.perf_counter() - t_start)

            med = statistics.median(durations)
            time_records.append({"n": size, "algorithm": alg_name, "median_s": med, "repeats": len(durations)})
            print(f"time  | n={size:>9,d} | {alg_name:15s} | {med:9.4f}s", flush=True)

        for alg_name, counted_fn in COUNTED.items():
            _, comps = counted_fn(dataset)
            ratio = comps / (size * math.log2(size))
            count_records.append({"n": size, "algorithm": alg_name, "comparisons": comps, "n_log2_n": size * math.log2(size)})
            print(f"count | n={size:>9,d} | {alg_name:15s} | {comps:>12,d} ({ratio:.3f} n log2 n)", flush=True)

    for filename, rows in (("python_times.csv", time_records), ("python_counts.csv", count_records)):
        out_path = os.path.join(args.outdir, filename)
        with open(out_path, mode="w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)
    print("Benchmark finished.")


if __name__ == "__main__":
    main()
