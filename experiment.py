"""
Empirical Performance Comparison
Randomized Quickselect vs Median of Medians
"""

import random
import time
from selection_algorithms import randomized_quickselect, median_of_medians


def run_experiment(size):

    arr = [random.randint(1, 100000) for _ in range(size)]
    k = size // 2

    arr1 = arr.copy()
    arr2 = arr.copy()

    # Randomized Quickselect
    start = time.time()
    randomized_quickselect(arr1, 0, len(arr1)-1, k)
    end = time.time()

    random_time = end - start

    # Median of Medians
    start = time.time()
    median_of_medians(arr2, k)
    end = time.time()

    deterministic_time = end - start

    return random_time, deterministic_time


# MAIN PROGRAM
if __name__ == "__main__":

    print("Starting Experiment...\n")

    sizes = [100, 1000, 5000, 10000]

    for s in sizes:

        t1, t2 = run_experiment(s)

        print(f"Input Size: {s}")
        print(f"Randomized Quickselect Time: {t1:.6f} seconds")
        print(f"Median of Medians Time: {t2:.6f} seconds")
        print("----------------------------------")