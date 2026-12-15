# Project Reflection & Analytical Observations

**What Surprised Us?**
- **C++ Cache Crossover:** In compiled C++ (`-O2`), Heap Sort was the *fastest* algorithm for input sizes up to $n \approx 10^5$ (taking roughly 0.6x the runtime of Quicksort and Merge Sort), yet it became ~2.3x *slower* than Quicksort at $n = 10^7$. Its amortized cost per $n \log_2 n$ stayed flat for cache-resident arrays and spiked once the array exceeded the 2 MiB L2 cache.
- **Python Comparison Dominance:** In Python, Heap Sort remained the slowest algorithm across all large sizes, directly reflecting its higher comparison count (~$1.85 n \log_2 n$ compared to ~$0.94 n \log_2 n$ for Merge Sort).
- **Benchmark Verification:** An initial bug where the PRNG was re-seeded per element produced identical keys and caused Quicksort to exhibit quadratic runtime; checking comparison counts immediately caught the anomaly.

**Future Directions:**
- Measure hardware cache misses directly using Linux `perf stat` rather than inferring memory bottlenecks solely from wall-clock timings.
- Implement and benchmark a $d$-ary heap (e.g., 4-ary heap) to evaluate whether reduced tree height improves cache locality.
- Extend experiments to sorted, reverse-sorted, and nearly-sorted inputs to observe worst-case pivot behavior.
