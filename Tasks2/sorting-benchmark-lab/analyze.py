"""Generate log-log performance plots and growth slope metrics from benchmark CSV."""
import csv
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INPUT_CSV = "results/results.csv"
DISTRIBUTIONS = ["sorted", "reversed", "random"]
PLOT_STYLES = {
    "insertion": ("tab:red", "o"),
    "merge": ("tab:blue", "s"),
    "quick (last pivot)": ("tab:orange", "^"),
    "quick (random pivot)": ("tab:green", "v"),
    "python sorted()": ("tab:purple", "D"),
}


def read_benchmark_data():
    grouped = {}
    with open(INPUT_CSV, mode="r") as f:
        for row in csv.DictReader(f):
            key = (row["case"], row["algorithm"])
            grouped.setdefault(key, []).append((int(row["n"]), float(row["median_s"])))
    for series in grouped.values():
        series.sort()
    return grouped


def compute_log_slope(points, min_size=2000):
    log_pts = [(math.log(n), math.log(t)) for n, t in points if n >= min_size and t > 0]
    if len(log_pts) < 2:
        return float("nan")
    mean_x = sum(p[0] for p in log_pts) / len(log_pts)
    mean_y = sum(p[1] for p in log_pts) / len(log_pts)
    numerator = sum((x - mean_x) * (y - mean_y) for x, y in log_pts)
    denominator = sum((x - mean_x) ** 2 for x, _ in log_pts)
    return numerator / denominator


def main():
    os.makedirs("results", exist_ok=True)
    grouped_data = read_benchmark_data()

    # Plot 1: 3-panel log-log runtime comparison
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.4), sharey=True)
    for ax, dist in zip(axes, DISTRIBUTIONS):
        for (case_name, alg_name), pts in grouped_data.items():
            if case_name != dist:
                continue
            color, marker = PLOT_STYLES[alg_name]
            ax.plot([p[0] for p in pts], [p[1] for p in pts], marker=marker, color=color, label=alg_name)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(f"{dist.capitalize()} Input")
        ax.set_xlabel("Input Size (n)")
        ax.grid(True, which="both", alpha=0.3)

    axes[0].set_ylabel("Median Time (seconds)")
    axes[0].legend(fontsize=8)
    fig.suptitle("Runtime Scaling vs. Input Size (Log-Log Scale)")
    fig.tight_layout()
    fig.savefig("results/time_vs_n.png", dpi=160)

    # Plot 2: Random input compared against asymptotic reference curves
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    for alg_name in ["insertion", "merge", "quick (last pivot)"]:
        pts = grouped_data[("random", alg_name)]
        color, marker = PLOT_STYLES[alg_name]
        ax.plot([p[0] for p in pts], [p[1] for p in pts], marker=marker, color=color, label=alg_name)

    ref_n = 2000
    t_ins_ref = dict(grouped_data[("random", "insertion")])[ref_n]
    t_mrg_ref = dict(grouped_data[("random", "merge")])[ref_n]
    all_n = [1000, 2000, 5000, 10000, 20000, 50000, 100000]

    ax.plot([n for n in all_n if n <= 10000], [t_ins_ref * (n / ref_n) ** 2 for n in all_n if n <= 10000],
            "k--", lw=1, label="O(n^2) reference")
    ax.plot(all_n, [t_mrg_ref * (n * math.log(n)) / (ref_n * math.log(ref_n)) for n in all_n],
            "k:", lw=1.4, label="O(n log n) reference")

    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.grid(True, which="both", alpha=0.3)
    ax.set_xlabel("Input Size (n)")
    ax.set_ylabel("Median Time (seconds)")
    ax.set_title("Random Input vs. Asymptotic Reference Curves")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig("results/random_vs_reference.png", dpi=160)

    # Export estimated slopes table
    summary_rows = ["case,algorithm,slope(n>=2000),time_at_largest_n_s,largest_n"]
    for (case_name, alg_name), pts in sorted(grouped_data.items()):
        slope_val = compute_log_slope(pts)
        summary_rows.append(f"{case_name},{alg_name},{slope_val:.2f},{pts[-1][1]:.4f},{pts[-1][0]}")

    with open("results/slopes.csv", "w") as out_f:
        out_f.write("\n".join(summary_rows) + "\n")
    print("\n".join(summary_rows))


if __name__ == "__main__":
    main()
