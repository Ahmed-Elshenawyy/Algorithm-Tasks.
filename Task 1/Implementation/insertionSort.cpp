#include <iostream>
#include <vector>
#include <chrono>

using namespace std;

// دالة مساعدة لطباعة عناصر المصفوفة
void displayVector(const string& label, const vector<int>& items) {
    cout << label;
    for (size_t i = 0; i < items.size(); ++i) {
        cout << items[i] << (i + 1 < items.size() ? " " : "");
    }
    cout << "\n";
}

// تنفيذ خوارزمية Insertion Sort وحساب مقاييس الأداء
void performInsertionSort(vector<int>& values) {
    size_t count = values.size();
    long long totalComparisons = 0;
    long long totalShifts = 0;

    auto startTime = chrono::high_resolution_clock::now();

    for (size_t step = 1; step < count; ++step) {
        int currentElement = values[step];
        int prevIndex = static_cast<int>(step) - 1;

        while (prevIndex >= 0) {
            ++totalComparisons;
            if (values[prevIndex] > currentElement) {
                values[prevIndex + 1] = values[prevIndex];
                ++totalShifts;
                --prevIndex;
            } else {
                break;
            }
        }
        values[prevIndex + 1] = currentElement;
    }

    auto endTime = chrono::high_resolution_clock::now();
    auto elapsed = chrono::duration_cast<chrono::microseconds>(endTime - startTime);

    cout << "Total Comparisons: " << totalComparisons << "\n";
    cout << "Total Shifts: " << totalShifts << "\n";
    cout << "Time Taken: " << elapsed.count() << " us\n";
}

int main() {
    vector<int> numbers = {42, 19, 35, 8, 27};

    displayVector("Before Sorting: ", numbers);
    performInsertionSort(numbers);
    displayVector("After Sorting:  ", numbers);

    return 0;
}
