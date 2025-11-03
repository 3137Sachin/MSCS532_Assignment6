"""
    Week 6 Assignment
    Sachin Karki
    Satish Penmatsa
    2025 Fall - Algorithms and Data Structures (MSCS-532-M80) - Full Term
    University of the Cumberland – Kentucky
"""

import random
import time

# Randomized Quickselect Algo
def randomized_select(arr, k):
    if len(arr) == 1:
        return arr[0]
    pivot = random.choice(arr)
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    if k < len(left):
        return randomized_select(left, k)
    elif k < len(left) + len(mid):
        return pivot
    else:
        return randomized_select(right, k - len(left) - len(mid))

# Deterministic Median-of-Medians Algo
def deterministic_select(arr, k):
    if len(arr) <= 5:
        return sorted(arr)[k]
    groups = [arr[i:i + 5] for i in range(0, len(arr), 5)]
    medians = [sorted(g)[len(g)//2] for g in groups]
    pivot = deterministic_select(medians, len(medians)//2)
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    if k < len(left):
        return deterministic_select(left, k)
    elif k < len(left) + len(mid):
        return pivot
    else:
        return deterministic_select(right, k - len(left) - len(mid))

# Test function
def test():
    sizes = [10000, 50000, 1000000]
    for n in sizes:
        print(f"Size: {n}")
        random_data = [random.randint(0, 100000) for _ in range(n)]
        sorted_data = list(range(n))
        reverse_data = list(range(n, 0, -1))
        datasets = {"Random": random_data, "Sorted": sorted_data, "Reverse": reverse_data}
        for name, data in datasets.items():
            k = n // 2

            # Deterministic
            start = time.time()
            det = deterministic_select(data.copy(), k)
            det_time = time.time() - start

            # Randomized
            start = time.time()
            rand = randomized_select(data.copy(), k)
            rand_time = time.time() - start
            print(f"{name}: Det {det_time:.4f}s, Rand {rand_time:.4f}s (Median: {det})")

if __name__ == "__main__":
    random.seed(42) # For Stability
    test()