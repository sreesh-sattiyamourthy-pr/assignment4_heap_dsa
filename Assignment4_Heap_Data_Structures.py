"""
Assignment 4: Heap Data Structures: Implementation, Analysis, and Applications

This single Python file contains:
 - A clear, idiomatic implementation of Heapsort (max-heap) using a list as the underlying array.
 - Implementations of Merge Sort and Quick Sort used for empirical comparison.
 - A PriorityQueue class (max-heap) with Task objects, supporting insert, extract_max, change_priority, and is_empty.
 - Timing harness that compares Heapsort, Quick Sort, and Merge Sort on multiple input sizes and distributions (random, sorted, reverse-sorted).

NOTE: Run this file as a script. The timing experiments are modest by default; one can increase sizes for heavier benchmarking.
"""

from dataclasses import dataclass, field
import random
import time
from typing import List, Any, Optional, Callable, Tuple

# -------------------------
# Heapsort implementation
# -------------------------

def heapify(arr: List[Any], n: int, i: int) -> None:
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def build_max_heap(arr: List[Any]) -> None:
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)


def heapsort(arr: List[Any]) -> List[Any]:
    a = arr.copy()
    n = len(a)
    build_max_heap(a)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        heapify(a, end, 0)
    return a

# -------------------------
# Merge Sort implementation
# -------------------------

def mergesort(arr: List[Any]) -> List[Any]:
    if len(arr) <= 1:
        return arr.copy()
    mid = len(arr) // 2
    left = mergesort(arr[:mid])
    right = mergesort(arr[mid:])
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

# -------------------------
# Quick Sort implementation (randomized pivot)
# -------------------------

def quicksort(arr: List[Any]) -> List[Any]:
    a = arr.copy()
    _quicksort_inplace(a, 0, len(a) - 1)
    return a


def _quicksort_inplace(a: List[Any], lo: int, hi: int) -> None:
    if lo < hi:
        p = _partition(a, lo, hi)
        _quicksort_inplace(a, lo, p - 1)
        _quicksort_inplace(a, p + 1, hi)


def _partition(a: List[Any], lo: int, hi: int) -> int:
    pivot_index = random.randint(lo, hi)
    a[pivot_index], a[hi] = a[hi], a[pivot_index]
    pivot = a[hi]
    i = lo
    for j in range(lo, hi):
        if a[j] <= pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[hi] = a[hi], a[i]
    return i

# -------------------------
# Priority Queue (max-heap) implementation
# -------------------------

@dataclass(order=True)
class Task:
    priority: int
    task_id: int = field(compare=False)
    arrival_time: Optional[float] = field(default=None, compare=False)
    deadline: Optional[float] = field(default=None, compare=False)
    data: Any = field(default=None, compare=False)

    def __repr__(self):
        return f"Task(id={self.task_id}, pri={self.priority})"

class PriorityQueue:
    def __init__(self):
        self.heap: List[Task] = []
        self._index_map = {}

    def _parent(self, i: int) -> int:
        return (i - 1) // 2
    def _left(self, i: int) -> int:
        return 2 * i + 1
    def _right(self, i: int) -> int:
        return 2 * i + 2

    def _swap(self, i: int, j: int) -> None:
        self._index_map[self.heap[i].task_id], self._index_map[self.heap[j].task_id] = j, i
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def insert(self, task: Task) -> None:
        i = len(self.heap)
        self.heap.append(task)
        self._index_map[task.task_id] = i
        self._sift_up(i)

    def _sift_up(self, i: int) -> None:
        while i > 0:
            p = self._parent(i)
            if self.heap[i].priority > self.heap[p].priority:
                self._swap(i, p)
                i = p
            else:
                break

    def extract_max(self) -> Task:
        if not self.heap:
            raise IndexError("extract_max from empty PriorityQueue")
        max_task = self.heap[0]
        last = self.heap.pop()
        del self._index_map[max_task.task_id]
        if self.heap:
            self.heap[0] = last
            self._index_map[last.task_id] = 0
            self._sift_down(0)
        return max_task

    def _sift_down(self, i: int) -> None:
        n = len(self.heap)
        while True:
            l = self._left(i)
            r = self._right(i)
            largest = i
            if l < n and self.heap[l].priority > self.heap[largest].priority:
                largest = l
            if r < n and self.heap[r].priority > self.heap[largest].priority:
                largest = r
            if largest != i:
                self._swap(i, largest)
                i = largest
            else:
                break

    def change_priority(self, task_id: int, new_priority: int) -> None:
        if task_id not in self._index_map:
            raise KeyError("task_id not found in priority queue")
        i = self._index_map[task_id]
        old_priority = self.heap[i].priority
        self.heap[i].priority = new_priority
        if new_priority > old_priority:
            self._sift_up(i)
        else:
            self._sift_down(i)

    def is_empty(self) -> bool:
        return not self.heap

    def __len__(self):
        return len(self.heap)

# -------------------------
# Timing / Empirical Comparison
# -------------------------

def time_sort(func: Callable[[List[int]], List[int]], arr: List[int]) -> float:
    t0 = time.perf_counter()
    _ = func(arr)
    t1 = time.perf_counter()
    return t1 - t0

def benchmark():
    sizes = [1000, 5000, 10000]
    distributions = {
        'random': lambda n: [random.randint(0, n) for _ in range(n)],
        'sorted': lambda n: list(range(n)),
        'reverse': lambda n: list(range(n, 0, -1))
    }
    results = []
    for name, gen in distributions.items():
        for n in sizes:
            arr = gen(n)
            times = {}
            for label, func in [('heapsort', heapsort), ('quicksort', quicksort), ('mergesort', mergesort)]:
                t = min(time_sort(func, arr) for _ in range(3))
                times[label] = t
            results.append((name, n, times))
            print(f"dist={name:7s} n={n:6d} -> heapsort={times['heapsort']:.6f}s quicksort={times['quicksort']:.6f}s mergesort={times['mergesort']:.6f}s")
    return results

# -------------------------
# Quick demonstration of PriorityQueue
# -------------------------

def demo_priority_queue():
    pq = PriorityQueue()
    for i in range(10):
        t = Task(priority=random.randint(1, 100), task_id=i)
        pq.insert(t)
    print("Initial heap:", pq.heap)
    print("Extracting top 3 tasks:")
    for _ in range(3):
        print(pq.extract_max())

    if len(pq) > 0:
        some_id = pq.heap[0].task_id
        print(f"Changing priority of task {some_id} to 200")
        pq.change_priority(some_id, 200)
        print("Top after change:", pq.heap[0])

if __name__ == '__main__':
    print("Running small benchmark (this may take a few seconds)...")
    results = benchmark()
    print("\nPriority queue demo:")
    demo_priority_queue()
