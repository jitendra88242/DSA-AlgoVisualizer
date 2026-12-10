# Developer Guide: How to Add New Algorithms

Adding a new sorting algorithm to the visualizer takes **4 simple steps**. Here is a complete guide using **Shell Sort** as an example.

---

## Step 1: Add Code Snippets (in `sorting_worker.py`)

At the top of `sorting_worker.py`, find the `ALGORITHMS_CODE` (Pseudocode) and `ALGORITHMS_CPP_CODE` (C++) dictionaries and add entries for your new algorithm. Make sure the indices map 1-to-1:

```python
# 1. Inside ALGORITHMS_CODE:
"Shell Sort": [
    "for gap = n/2 down to 1",                       # Index 0
    "  for i = gap to n - 1",                       # Index 1
    "    temp = array[i]",                          # Index 2
    "    while j >= gap and array[j-gap] > temp",   # Index 3
    "      array[j] = array[j-gap]",                # Index 4
    "    array[j] = temp"                           # Index 5
]

# 2. Inside ALGORITHMS_CPP_CODE:
"Shell Sort": [
    "for (int gap = n/2; gap > 0; gap /= 2) {",      # Index 0
    "  for (int i = gap; i < n; i++) {",            # Index 1
    "    int temp = arr[i];",                       # Index 2
    "    while (j >= gap && arr[j - gap] > temp)",  # Index 3
    "      arr[j] = arr[j - gap];",                 # Index 4
    "    arr[j] = temp;"                            # Index 5
]
```

---

## Step 2: Implement the Algorithm Method (in `sorting_worker.py`)

Implement the sorting routine inside the `SortingWorker` class. Ensure that:
1. You check `self._is_running` to support stopping.
2. You call `self.check_pause()` to support pausing.
3. You increment `self.comparisons` and `self.swaps` accordingly.
4. You emit `update_signal` and `stats_signal` followed by a `time.sleep(self.delay)`.

```python
    def shell_sort(self):
        n = len(self.array)
        gap = n // 2
        while gap > 0:
            if not self._is_running: return
            self.check_pause()

            # Line 0: for gap = n/2 down to 1
            self.update_signal.emit(
                self.array,
                {"sorted": list(self.sorted_indices)},
                f"Shell Sort: Checking gap size = {gap}",
                0
            )
            time.sleep(self.delay)

            for i in range(gap, n):
                if not self._is_running: return
                self.check_pause()

                # Line 1: for i = gap to n - 1
                self.update_signal.emit(
                    self.array,
                    {"pivot": [i], "sorted": list(self.sorted_indices)},
                    f"Shell Sort: Inner loop starting at index {i}",
                    1
                )
                time.sleep(self.delay)

                temp = self.array[i]
                # Line 2: temp = array[i]
                self.update_signal.emit(
                    self.array,
                    {"pivot": [i], "sorted": list(self.sorted_indices)},
                    f"Key temp = {temp} chosen at index {i}",
                    2
                )
                time.sleep(self.delay)

                j = i
                while j >= gap:
                    if not self._is_running: return
                    self.check_pause()

                    self.comparisons += 1
                    val_check = self.array[j - gap]
                    
                    # Line 3: while j >= gap and array[j-gap] > temp
                    self.update_signal.emit(
                        self.array,
                        {"compare": [j - gap, j], "sorted": list(self.sorted_indices)},
                        f"Comparing array[{j-gap}] ({val_check}) > temp ({temp})",
                        3
                    )
                    self.stats_signal.emit(self.comparisons, self.swaps)
                    time.sleep(self.delay)

                    if val_check > temp:
                        self.array[j] = val_check
                        self.swaps += 1
                        
                        # Line 4: array[j] = array[j-gap]
                        self.update_signal.emit(
                            self.array,
                            {"swap": [j, j - gap], "sorted": list(self.sorted_indices)},
                            f"Shifted array[{j-gap}] ({val_check}) right to index {j}",
                            4
                        )
                        self.stats_signal.emit(self.comparisons, self.swaps)
                        time.sleep(self.delay)
                        
                        j -= gap
                    else:
                        break

                self.array[j] = temp
                self.swaps += 1
                
                # Line 5: array[j] = temp
                self.update_signal.emit(
                    self.array,
                    {"swap": [j], "sorted": list(self.sorted_indices)},
                    f"Placed key ({temp}) at final sub-position {j}",
                    5
                )
                self.stats_signal.emit(self.comparisons, self.swaps)
                time.sleep(self.delay)

            gap //= 2
```

---

## Step 3: Route the Worker Thread Entrypoint (in `sorting_worker.py`)

Locate the `run()` method inside the `SortingWorker` class and add your algorithm route:

```diff
         try:
             n = len(self.array)
             if self.algorithm == "Bubble Sort":
                 self.bubble_sort()
+            elif self.algorithm == "Shell Sort":
+                self.shell_sort()
             elif self.algorithm == "Selection Sort":
                 self.selection_sort()
```

---

## Step 4: Register the Algorithm in the UI (in `main.py`)

Find where the algorithms are loaded into the combo box in the `__init__` constructor of `MainWindow` inside `main.py`, and add the name of your new algorithm:

```diff
         # Add items to combo box
         self.ui.combo_algorithm.addItems([
             "Bubble Sort",
             "Selection Sort",
             "Insertion Sort",
             "Merge Sort",
             "Quick Sort",
-            "Heap Sort"
+            "Heap Sort",
+            "Shell Sort"
         ])
```

That's it! When you save and restart the application, the new algorithm will appear in your dropdown list, load its Pseudocode/C++ lines automatically, and execute step highlights smoothly.
