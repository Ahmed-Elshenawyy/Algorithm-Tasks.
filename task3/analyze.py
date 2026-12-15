"""Generate performance visualizations and log-log slope metrics from benchmark CSVs."""
import csv
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SERIES_STYLE = {
    "heap": ("tab:red", "o"),
    "merge": ("tab:blue", "s"),
    "quick": ("tab:orange", "^"),
    "python sorted()": ("tab:purple", "D"),
    "std::sort": ("tab:green", "v"),
}
L2_CACHE_INTS = 2 * 1024 * 1024 // 4


def load_series(csv_path, value_col):
    grouped = {}
    with open(csv_path, mode="r") as f:
        for row in csv.DictReader(f):
            grouped.setdefault(row["algorithm"], []).append((int(row["n"]), float(row[value_col])))
    for series in grouped.values():
        series.sort()
    return grouped


def calc_log_slope(points, min_size=5000):
    pts = [(math.log(n), math.log(t)) for n, t in points if n >= min_size and t > 0]
    mean_x = sum(x for x, _ in pts) / len(pts)
    mean_y = sum(y for _, y in pts) / len(pts)
    return sum((x - mean_x) * (y - mean_y) for x, y in pts) / sum((x - mean_x) ** 2 for x, _ in pts)


def main():
    os.makedirs("results", exist_ok=True)
    py_times = load_series("results/python_times.csv", "median_s")
    py_comps = load_series("results/python_counts.csv", "comparisons")
    cpp_times = load_series("results/cpp_times.csv", "median_s")

    # Figure 1: Python runtime & normalized key comparisons
    fig, (ax_time, ax_comp) = plt.subplots(1, 2, figsize=(11, 4))
    for alg_name, pts in py_times.items():
        color, marker = SERIES_STYLE[alg_name]
        ax_time.plot(*zip(*pts), marker=marker, color=color, label=alg_name)
    ax_time.set_xscale("log")
    ax_time.set_yscale("log")
    ax_time.grid(True, which="both", alpha=0.3)
    ax_time.set_xlabel("Input Size (n)")
    ax_time.set_ylabel("Median Time (s)")
    ax_time.set_title("Python Runtime Scaling (Random Data)")
    ax_time.legend(fontsize=8)

    for alg_name, pts in py_comps.items():
        color, marker = SERIES_STYLE[alg_name]
        ax_comp.plot([n for n, _ in pts], [c / (n * math.log2(n)) for n, c in pts], marker=marker, color=color, label=alg_name)

    ref_lines = [
        (1.0, "1.0 (Merge Sort bound)"),
        (2 * math.log(2), "2 ln 2 = 1.39 (Quicksort avg)"),
        (2.0, "2.0 (Heap Sort bound)"),
    ]
    for y_val, label_txt in ref_lines:
        ax_comp.axhline(y_val, color="gray", ls=":", lw=1)
        ax_comp.text(1100, y_val + 0.02, label_txt, fontsize=7, color="gray")

    ax_comp.set_xscale("log")
    ax_comp.set_ylim(0.5, 2.3)
    ax_comp.grid(True, alpha=0.3)
    ax_comp.set_xlabel("Input Size (n)")
    ax_comp.set_ylabel("Comparisons / (n log2 n)")
    ax_comp.set_title("Normalized Key Comparisons")
    ax_comp.legend(fontsize=8, loc="lower right")
    fig.tight_layout()
    fig.savefig("results/fig_python.png", dpi=160)

    # Figure 2: C++ runtime & cache threshold analysis
    fig, (ax_cpp_t, ax_cpp_ns) = plt.subplots(1, 2, figsize=(11, 4))
    for alg_name, pts in cpp_times.items():
        color, marker = SERIES_STYLE[alg_name]
        ax_cpp_t.plot(*zip(*pts), marker=marker, color=color, label=alg_name)
        ax_cpp_ns.plot([n for n, _ in pts], [t * 1e9 / (n * math.log2(n)) for n, t in pts], marker=marker, color=color, label=alg_name)

    ax_cpp_t.set_xscale("log")
    ax_cpp_t.set_yscale("log")
    ax_cpp_t.grid(True, which="both", alpha=0.3)
    ax_cpp_t.set_xlabel("Input Size (n)")
    ax_cpp_t.set_ylabel("Median Time (s)")
    ax_cpp_t.set_title("C++ (-O2) Runtime Scaling")
    ax_cpp_t.legend(fontsize=8)

    ax_cpp_ns.axvline(L2_CACHE_INTS, color="k", ls="--", lw=1)
    ax_cpp_ns.text(L2_CACHE_INTS * 1.08, 7.0, "L2 Cache Limit\n(2 MiB)", fontsize=7)
    ax_cpp_ns.set_xscale("log")
    ax_cpp_ns.grid(True, alpha=0.3)
    ax_cpp_ns.set_xlabel("Input Size (n)")
    ax_cpp_ns.set_ylabel("Nanoseconds per (n log2 n)")
    ax_cpp_ns.set_title("C++ Amortized Cost per n log2 n")
    ax_cpp_ns.legend(fontsize=8, loc="upper left")
    fig.tight_layout()
    fig.savefig("results/fig_cpp.png", dpi=160)

    print("Python log-log slopes (n >= 5000):", {a: round(calc_log_slope(p), 2) for a, p in py_times.items()})
    print("C++ log-log slopes (n >= 5000):", {a: round(calc_log_slope(p), 2) for a, p in cpp_times.items()})


if __name__ == "__main__":
    main()
