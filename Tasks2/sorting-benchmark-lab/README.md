# Sorting Algorithms Benchmark Lab

An empirical benchmarking suite comparing **Insertion Sort**, **Merge Sort**, **Quicksort (last-element pivot)**, **Randomized Quicksort**, and Python's built-in `sorted()` (**Timsort**) across **sorted**, **reverse-sorted**, and **random** datasets.

## Project Structure

| File | Description |
|---|---|
| `sorts.py` | Core implementations of all sorting algorithms |
| `test_sorts.py` | Unit test suite covering edge cases, stability, and standard examples |
| `benchmark.py` | Timing script that executes experiments and outputs `results.csv` |
| `analyze.py` | Visualization script generating log-log plots and slope metrics (`slopes.csv`) |
| `report.pdf` | Detailed two-page empirical analysis and benchmark report |
| `REFLECTION.md` | Key takeaways and potential future enhancements |

## Execution Commands

```bash
python -m unittest test_sorts.py   # Run unit tests
python benchmark.py               # Run full benchmark suite (~1.5 mins)
python benchmark.py --quick       # Run fast verification on smaller inputs
python analyze.py                 # Generate runtime plots and slope tables
