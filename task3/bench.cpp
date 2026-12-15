// C++ Benchmark: Heap Sort vs Merge Sort vs Quicksort vs std::sort
// Compile: g++ -O2 -std=c++17 -o bench bench.cpp
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <random>
#include <vector>

using namespace std;
using SteadyClock = chrono::steady_clock;

static void max_heapify(vector<int>& arr, size_t root, size_t heap_size) {
    while (true) {
        size_t left = 2 * root + 1;
        size_t right = left + 1;
        size_t largest = root;

        if (left < heap_size && arr[left] > arr[largest]) largest = left;
        if (right < heap_size && arr[right] > arr[largest]) largest = right;
        if (largest == root) break;

        swap(arr[root], arr[largest]);
        root = largest;
    }
}

static void heap_sort(vector<int>& arr) {
    size_t len = arr.size();
    for (size_t idx = len / 2; idx-- > 0;) {
        max_heapify(arr, idx, len);
    }
    for (size_t end = len; end-- > 1;) {
        swap(arr[0], arr[end]);
        max_heapify(arr, 0, end);
    }
}

static void merge_sort_recursive(vector<int>& arr, vector<int>& buffer, size_t low, size_t high) {
    if (high - low < 2) return;
    size_t mid = low + (high - low) / 2;
    merge_sort_recursive(arr, buffer, low, mid);
    merge_sort_recursive(arr, buffer, mid, high);

    size_t i = low, j = mid, k = low;
    while (i < mid && j < high) {
        buffer[k++] = (arr[i] <= arr[j]) ? arr[i++] : arr[j++];
    }
    while (i < mid) buffer[k++] = arr[i++];
    while (j < high) buffer[k++] = arr[j++];
    copy(buffer.begin() + low, buffer.begin() + high, arr.begin() + low);
}

static void merge_sort(vector<int>& arr) {
    vector<int> buffer(arr.size());
    merge_sort_recursive(arr, buffer, 0, arr.size());
}

static void quick_sort_hybrid(vector<int>& arr, long low, long high) {
    while (low < high) {
        int pivot = arr[high];
        long store = low - 1;
        for (long scan = low; scan < high; ++scan) {
            if (arr[scan] <= pivot) {
                swap(arr[++store], arr[scan]);
            }
        }
        swap(arr[store + 1], arr[high]);
        long p_idx = store + 1;

        if (p_idx - low < high - p_idx) {
            quick_sort_hybrid(arr, low, p_idx - 1);
            low = p_idx + 1;
        } else {
            quick_sort_hybrid(arr, p_idx + 1, high);
            high = p_idx - 1;
        }
    }
}

static void quick_sort(vector<int>& arr) {
    quick_sort_hybrid(arr, 0, static_cast<long>(arr.size()) - 1);
}

static void builtin_sort(vector<int>& arr) {
    sort(arr.begin(), arr.end());
}

int main() {
    struct SortEntry {
        const char* label;
        void (*fn)(vector<int>&);
    };

    SortEntry entries[] = {
        {"heap", heap_sort},
        {"merge", merge_sort},
        {"quick", quick_sort},
        {"std::sort", builtin_sort}
    };

    long test_sizes[] = {
        1000, 2000, 5000, 10000, 20000, 50000, 100000,
        200000, 500000, 1000000, 2000000, 5000000, 10000000
    };

    puts("n,algorithm,median_s");
    for (long n : test_sizes) {
        mt19937 gen(314 + n);
        vector<int> source(n);
        for (auto& val : source) val = static_cast<int>(gen() % (10 * n));

        vector<int> reference = source;
        sort(reference.begin(), reference.end());

        int trials = (n <= 100000) ? 15 : (n <= 1000000) ? 7 : 3;
        for (auto& entry : entries) {
            vector<double> durations;
            for (int t = 0; t < trials; ++t) {
                vector<int> copy_arr = source;
                auto start_tp = SteadyClock::now();
                entry.fn(copy_arr);
                auto end_tp = SteadyClock::now();

                if (copy_arr != reference) {
                    fprintf(stderr, "Verification failed for %s at n=%ld\n", entry.label, n);
                    return 1;
                }
                durations.push_back(chrono::duration<double>(end_tp - start_tp).count());
            }
            sort(durations.begin(), durations.end());
            printf("%ld,%s,%.6f\n", n, entry.label, durations[durations.size() / 2]);
            fflush(stdout);
        }
    }
    return 0;
}
