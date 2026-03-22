import matplotlib.pyplot as plt
import time
import random
from quicksort import QuickSortAlgorithms

def generate_random(n):
    return [random.randint(1, 1000) for _ in range(n)]

sizes = [1000, 3000, 5000, 8000]
random_times = []
det_times = []

qs = QuickSortAlgorithms()

for size in sizes:
    arr = generate_random(size)

    a1 = arr.copy()
    start = time.perf_counter()
    qs.randomized_sort(a1)
    random_times.append(time.perf_counter() - start)

    a2 = arr.copy()
    start = time.perf_counter()
    qs.deterministic_sort(a2)
    det_times.append(time.perf_counter() - start)

plt.plot(sizes, random_times, marker='o', label='Randomized QS')
plt.plot(sizes, det_times, marker='o', label='Deterministic QS')

plt.xlabel("Input Size")
plt.ylabel("Execution Time (seconds)")
plt.title("Quicksort Performance Comparison")
plt.legend()

plt.savefig("performance_graph.png")
plt.show()