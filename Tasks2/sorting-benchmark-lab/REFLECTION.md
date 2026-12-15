# Project Reflection & Key Takeaways

**Key Surprises from the Experiments:**
- Standard Quicksort (selecting the last element as the pivot) turned out to be the *slowest* algorithm on already-sorted arrays—performing even worse than Insertion Sort on reversed inputs—whereas Insertion Sort ranked second fastest on sorted data.
- Python's built-in `sorted()` (Timsort) outperformed our custom Merge Sort by 5x to 10x on randomized inputs and finished nearly instantaneously on sorted and reversed arrays (~0.0006s for $n = 100,000$) because it exploits pre-existing ordered runs.
- Introducing pivot randomization completely eliminated the $O(n^2)$ worst-case degradation in Quicksort.

**Future Improvements & Next Steps:**
- **Hybrid Sorting:** Implement a threshold $k$ where Quicksort or Merge Sort falls back to Insertion Sort for small sub-arrays, and benchmark different $k$ values to find the optimal cutoff.
- **Operation Counting:** Track exact comparison and element-shift counts alongside wall-clock time to isolate pure algorithmic complexity from Python interpreter overhead.
- **Cross-Language Validation:** Port the benchmark suite to C++ to verify whether the exact same performance crossover points occur in a compiled language.
