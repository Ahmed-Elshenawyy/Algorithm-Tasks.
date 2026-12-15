"""Execution script to benchmark sorting algorithms across input distributions.

Commands:
    python benchmark.py          # Full benchmark run -> results/results.csv
    python benchmark.py --quick  # Fast verification run on smaller sizes
"""
import argparse
import csv
import gc
import os
import random
import statistics
import time

from sorts import ALGORITHMS

FULL_SIZES = [1_000, 2_000, 5_000, 10_000, 20_000, 50_000, 100_000]
FAST_SIZES = [500, 1_000, 2_000]
INPUT_DISTRIBUTIONS = ["sorted", "reversed", "random"]

# Cap quadratic cases at n = 10,000 to keep pure-Python runtime practical
MAX_QUADRATIC_N = 10_000
QUADRATIC_PAIRS = {
    ("insertion", "reversed"),
    ("insertion", "random"),
    ("quick (last pivot)", "sorted"),
    ("quick (last pivot)", "reversed"),
}

BASE_SEED = 314


def generate_dataset(dist_type, size, rng):
    if dist_type == "sorted":
        return list(range(size))
    if dist_type == "reversed":
        return list(range(size, 0, -1))
    return [rng.randint(0, 10 * size) for _ in range(size)]


def get_trial_count(size):
    if size <= 2_000:
        return 5
    return 3 if size <= 20_000 else 2


def measure_execution(sort_fn, dataset):
    gc.collect()
    start_t = time.perf_counter()
    sort_fn(dataset)
    return time.perf_counter() - start_t


def main():
    parser = argparse.ArgumentParser(description="Run sorting algorithm benchmarks.")
    parser.add_argument("--quick", action="store_true", help="Use smaller array sizes")
    parser.add_argument("--out", default="results/results.csv", help="Output CSV path")
    args = parser.parse_args()

    target_sizes = FAST_SIZES if args.quick else FULL_SIZES
    out_dir = os.path.dirname(args.out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    records = []
    for dist_type in INPUT_DISTRIBUTIONS:
        for size in target_sizes:
            rng = random.Random(BASE_SEED + size)
            sample_data = generate_dataset(dist_type, size, rng)

            for alg_name, sort_fn in ALGORITHMS.items():
                if (alg_name, dist_type) in QUADRATIC_PAIRS and size > MAX_QUADRATIC_N:
                    continue

                trials = get_trial_count(size)
                durations = [measure_execution(sort_fn, sample_data) for _ in range(trials)]
                med_time = statistics.median(durations)

                records.append({
                    "case": dist_type,
                    "n": size,
                    "algorithm": alg_name,
                    "median_s": med_time,
                    "min_s": min(durations),
                    "repeats": trials,
                })
                print(f"{dist_type:9s} | n={size:>7,d} | {alg_name:22s} | {med_time:10.4f}s", flush=True)

    with open(args.out, "w", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)
    print(f"Benchmark complete. Results written to {args.out}")


if __name__ == "__main__":
    main()
