# MSCS532\_Assignment6

MSCS532\_Assignment6



Description



This program compares two versions of selection algorithms for finding the k-th smallest element (here, the median) in an array:



Deterministic Selection – uses Median of Medians to guarantee worst-case linear time.

Randomized Selection – uses a random pivot (like Randomized Quickselect) for expected linear time.



It tests with different input types (random, sorted, and reverse-sorted lists) and prints the time taken on each set.



Requirements



Python 3.8 or newer

Works on Windows, macOS, or Linux



Installation and Running



Save the file as selection\_algorithms.py on your computer.

Open a terminal or command prompt and navigate to the file.

Run: python or python3 selection\_algorithms.py

The program will start and show time taken for each test case.



Example Output



Size: 10000

Random: Det 0.0040s, Rand 0.0020s (Median: 50910)

Sorted: Det 0.0020s, Rand 0.0010s (Median: 5000)

Reverse: Det 0.0030s, Rand 0.0010s (Median: 5001)

Size: 50000

Random: Det 0.0212s, Rand 0.0076s (Median: 50206)

Sorted: Det 0.0150s, Rand 0.0090s (Median: 25000)

Reverse: Det 0.0170s, Rand 0.0110s (Median: 25001)

Size: 1000000

Random: Det 0.7433s, Rand 0.2644s (Median: 49958)

Sorted: Det 0.5593s, Rand 0.2558s (Median: 500000)

Reverse: Det 0.6187s, Rand 0.2036s (Median: 500001)

Test sizes used = \[10000, 50000, 1000000]



Findings



Reviewing the results, the Randomized Selection was consistently faster than the Deterministic Selection across all input sizes and distributions, often by a factor of 2-3x. I tested on random, sorted, and reverse-sorted arrays of 10,000, 50,000, and 1,000,000 elements, measuring the time to find the median. For random data, Randomized was about 2x faster (e.g., 0.2644s vs. 0.7433s for 1M elements). Even on sorted and reverse-sorted inputs—which could be adversarial for non-randomized versions—the Randomized algorithm held up well, likely due to random pivot selection avoiding worst-case scenarios, and was still 2-3x faster.

This makes sense theoretically: Both are O(n) in their respective complexities (worst-case for Deterministic, expected for Randomized), but the Deterministic approach has higher constant factors from computing medians of groups and recursive pivot selection. In practice, Randomized is quicker and more efficient for typical use. For very large or adversarial datasets, the Deterministic guarantee might be preferable, but Randomized seems superior for speed in these tests. Correct me if I'm wrong.

