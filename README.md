# README — Assignment 4: Heap Data Structures: Implementation, Analysis, and Applications

## Project Overview
This project demonstrates the implementation and analysis of heap data structures and their applications in sorting and priority queue operations. It includes:
- A complete **Heapsort** algorithm implementation using a **max-heap**.
- Comparison of **Heapsort**, **Quicksort**, and **Merge Sort** using empirical benchmarks.
- A **Priority Queue** implemented with a **max-heap**, supporting operations such as insertion, extraction, and priority modification.
- Automated timing analysis to compare algorithm performance on various input distributions (random, sorted, and reverse-sorted arrays).

The objective is to understand the efficiency and behavior of heaps in sorting and scheduling applications and to explore their real-world relevance in algorithm design.

---

## Files Included
1. **Assignment4_Heap_Data_Structures.py** — Main Python file containing:
   - Heapsort, Quicksort, and Merge Sort implementations  
   - Priority Queue and Task class definitions  
   - Benchmarking and demonstration code

2. **Heap_Report.pdf ** — Detailed written report analyzing implementation, time complexity, and observed benchmark results.

3. **README.md** — This file, providing setup instructions and project summary.

---

## How to Run the Code

### Requirements
Ensure you have:
- Python 3.8 or later installed  
- No additional libraries are required beyond Python’s standard library  

### Steps to Execute
1. **Clone or Download the Repository**
   ```bash
   git clone 
   cd Heap_Data_Structures_Assignment
   ```

2. **Run the Program**
   ```bash
   python Assignment4_Heap_Data_Structures.py
   ```

3. **Expected Output**
   Example output:
   ```
   Running small benchmark (this may take a few seconds)...
   dist=random  n=10000 -> heapsort=0.022933s quicksort=0.013387s mergesort=0.015727s
   dist=sorted  n=10000 -> heapsort=0.023363s quicksort=0.012435s mergesort=0.009819s
   dist=reverse n=10000 -> heapsort=0.030804s quicksort=0.018238s mergesort=0.015317s

   Priority queue demo:
   Initial heap: [Task(id=6, pri=97), Task(id=7, pri=89), ...]
   Extracting top 3 tasks:
   Task(id=6, pri=97)
   Task(id=7, pri=89)
   Task(id=1, pri=62)
   Changing priority of task 5 to 200
   Top after change: Task(id=5, pri=200)
   ```

---

## Summary of Findings
- **Heapsort Performance:**  
  Heapsort consistently maintained **O(n log n)** time complexity across random, sorted, and reverse-sorted data. However, due to higher constant factors and frequent swaps, it performed slightly slower than Quicksort and Merge Sort in empirical tests.  

- **Comparative Results:**  
  - Quicksort achieved the fastest execution times overall due to better cache utilization and lower overhead.  
  - Merge Sort remained stable with predictable O(n log n) behavior but consumed more memory.  
  - Heapsort was the most consistent in runtime across input types, making it ideal when deterministic performance is required.  

- **Priority Queue Functionality:**  
  The Priority Queue, implemented using a binary max-heap, efficiently handled dynamic task scheduling. Core operations — `insert()`, `extract_max()`, and `change_priority()` — all ran in **O(log n)** time, confirming theoretical expectations. The demonstration validated that tasks were processed in the correct order of priority and that the heap property was preserved after modifications.  

---

## Key Takeaways
- **Heaps** provide a robust, consistent method for sorting and priority management.  
- **Heapsort** guarantees O(n log n) runtime in all cases and uses minimal additional space.  
- **Priority Queues** built with heaps enable efficient dynamic scheduling, commonly used in real-world systems such as process scheduling, event simulation, and shortest-path algorithms.  
- Empirical results align with theoretical predictions, reaffirming heaps’ importance in algorithm design.

---

## Author
**Sreesh Sattiyamourthy**  
Course: Data Structures and Algorithms  
Assignment 4 — Heap Data Structures  
Instructor: Dr. Brandon Bass
Institution: University of the Cumberlands
