#include <iostream>
#include <vector>
#include <chrono>
#include <algorithm>
#include <random>

using namespace std;

// هيكل لتخزين إحصائيات الأداء لكل تجربة
struct BenchmarkStats {
    long long totalComparisons;
    long long totalShifts;
    long long elapsedMicros;
};

// دالة تنفيذ خوارزمية Insertion Sort مع حساب المقارنات والإزاحات والزمن
BenchmarkStats runInsertionBenchmark(vector<int>& data) {
    size_t length = data.size();
    long long compCount = 0;
    long long shiftCount = 0;

    auto tStart = chrono::high_resolution_clock::now();

    for (size_t idx = 1; idx < length; ++idx) {
        int currentVal = data[idx];
        int pos = static_cast<int>(idx) - 1;

        while (pos >= 0) {
            ++compCount;
            if (data[pos] > currentVal) {
                data[pos + 1] = data[pos];
                ++shiftCount;
                --pos;
            } else {
                break;
            }
        }
        data[pos + 1] = currentVal;
    }

    auto tEnd = chrono::high_resolution_clock::now();
    auto elapsed = chrono::duration_cast<chrono::microseconds>(tEnd - tStart);

    return {compCount, shiftCount, elapsed.count()};
}

// دالة مساعدة لطباعة صف واحد من نتائج الجدول
void printRow(int size, const string& caseLabel, const BenchmarkStats& stats) {
    cout << size << "\t" << caseLabel << "\t\t"
         << stats.totalComparisons << "\t\t"
         << stats.totalShifts << "\t\t"
         << stats.elapsedMicros << "\n";
}

int main() {
    const vector<int> inputSizes = {100, 500, 1000, 2000, 5000};

    random_device randDev;
    mt19937 rng(randDev());
    uniform_int_distribution<int> dist(1, 100000);

    cout << "Size(n)\tInput Type\tComparisons\tShifts\t\tTime (us)\n";
    cout << "==================================================================\n";

    for (int currentSize : inputSizes) {
        // 1. تجهيز مصفوفة عشوائية (Average Case)
        vector<int> avgCase(currentSize);
        for (int& element : avgCase) {
            element = dist(rng);
        }

        // 2. تجهيز مصفوفة مرتبة تصاعدياً (Best Case)
        vector<int> bestCase = avgCase;
        sort(bestCase.begin(), bestCase.end());

        // 3. تجهيز مصفوفة مرتبة تنازلياً (Worst Case)
        vector<int> worstCase(bestCase.rbegin(), bestCase.rend());

        // تشغيل القياسات وطباعة النتائج
        printRow(currentSize, "Random", runInsertionBenchmark(avgCase));
        printRow(currentSize, "Sorted", runInsertionBenchmark(bestCase));
        printRow(currentSize, "Reverse", runInsertionBenchmark(worstCase));

        cout << "------------------------------------------------------------------\n";
    }

    return 0;
}
