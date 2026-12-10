import time
from PySide6.QtCore import QThread, Signal

# Pseudocode definitions for all sorting algorithms
ALGORITHMS_CODE = {
    "Bubble Sort": [
        "do",
        "  swapped = false",
        "  for i = 0 to unsorted_length - 2",
        "    if array[i] > array[i + 1]",
        "      swap(array[i], array[i + 1])",
        "      swapped = true",
        "while swapped"
    ],
    "Selection Sort": [
        "for i = 0 to n - 1",
        "  min_idx = i",
        "  for j = i + 1 to n - 1",
        "    if array[j] < array[min_idx]",
        "      min_idx = j",
        "  if min_idx != i",
        "    swap(array[i], array[min_idx])"
    ],
    "Insertion Sort": [
        "for i = 1 to n - 1",
        "  key = array[i]",
        "  j = i - 1",
        "  while j >= 0 and array[j] > key",
        "    array[j + 1] = array[j]",
        "    j = j - 1",
        "  array[j + 1] = key"
    ],
    "Merge Sort": [
        "mergeSort(array, l, r):",
        "  if l < r",
        "    mid = (l + r) / 2",
        "    mergeSort(l, mid)",
        "    mergeSort(mid + 1, r)",
        "    merge(l, mid, r)"
    ],
    "Quick Sort": [
        "quickSort(array, low, high):",
        "  if low < high",
        "    pi = partition(array, low, high)",
        "    quickSort(low, pi - 1)",
        "    quickSort(pi + 1, high)"
    ],
    "Heap Sort": [
        "buildMaxHeap(array)",
        "for i = n - 1 down to 1",
        "  swap(array[0], array[i])",
        "  heapify(array, 0, i)"
    ]
}

# C++ code definitions for all sorting algorithms (1-to-1 line mapping)
ALGORITHMS_CPP_CODE = {
    "Bubble Sort": [
        "do {",
        "  swapped = false;",
        "  for (int i = 0; i < n - i_pass - 1; i++) {",
        "    if (arr[i] > arr[i + 1]) {",
        "      swap(arr[i], arr[i + 1]);",
        "      swapped = true;",
        "} while (swapped);"
    ],
    "Selection Sort": [
        "for (int i = 0; i < n - 1; i++) {",
        "  int min_idx = i;",
        "  for (int j = i + 1; j < n; j++) {",
        "    if (arr[j] < arr[min_idx])",
        "      min_idx = j;",
        "  if (min_idx != i)",
        "    swap(arr[i], arr[min_idx]);"
    ],
    "Insertion Sort": [
        "for (int i = 1; i < n; i++) {",
        "  int key = arr[i];",
        "  int j = i - 1;",
        "  while (j >= 0 && arr[j] > key) {",
        "    arr[j + 1] = arr[j];",
        "    j = j - 1;",
        "  arr[j + 1] = key;"
    ],
    "Merge Sort": [
        "void mergeSort(int arr[], int l, int r) {",
        "  if (l < r) {",
        "    int mid = l + (r - l) / 2;",
        "    mergeSort(arr, l, mid);",
        "    mergeSort(arr, mid + 1, r);",
        "    merge(arr, l, mid, r);"
    ],
    "Quick Sort": [
        "void quickSort(int arr[], int low, int high) {",
        "  if (low < high) {",
        "    int pi = partition(arr, low, high);",
        "    quickSort(arr, low, pi - 1);",
        "    quickSort(arr, pi + 1, high);"
    ],
    "Heap Sort": [
        "buildMaxHeap(arr, n);",
        "for (int i = n - 1; i > 0; i--) {",
        "  swap(arr[0], arr[i]);",
        "  heapify(arr, i, 0);"
    ]
}

ALGORITHMS_PY_CODE = {
    "Bubble Sort": [
        "while True:",
        "    swapped = False",
        "    for i in range(len(arr) - 1):",
        "        if arr[i] > arr[i + 1]:",
        "            arr[i], arr[i + 1] = arr[i + 1], arr[i]",
        "            swapped = True",
        "    if not swapped: break"
    ],
    "Selection Sort": [
        "for i in range(n):",
        "    min_idx = i",
        "    for j in range(i + 1, n):",
        "        if arr[j] < arr[min_idx]:",
        "            min_idx = j",
        "    if min_idx != i:",
        "        arr[i], arr[min_idx] = arr[min_idx], arr[i]"
    ],
    "Insertion Sort": [
        "for i in range(1, n):",
        "    key = arr[i]",
        "    j = i - 1",
        "    while j >= 0 and arr[j] > key:",
        "        arr[j + 1] = arr[j]",
        "        j = j - 1",
        "    arr[j + 1] = key"
    ],
    "Merge Sort": [
        "def merge_sort(arr, l, r):",
        "    if l < r:",
        "        mid = (l + r) // 2",
        "        merge_sort(arr, l, mid)",
        "        merge_sort(arr, mid + 1, r)",
        "        merge(arr, l, mid, r)"
    ],
    "Quick Sort": [
        "def quick_sort(arr, low, high):",
        "    if low < high:",
        "        pi = partition(arr, low, high)",
        "        quick_sort(arr, low, pi - 1)",
        "        quick_sort(arr, pi + 1, high)"
    ],
    "Heap Sort": [
        "build_max_heap(arr)",
        "for i in range(n - 1, 0, -1):",
        "    arr[0], arr[i] = arr[i], arr[0]",
        "    heapify(arr, i, 0)"
    ]
}

ALGORITHMS_JAVA_CODE = {
    "Bubble Sort": [
        "do {",
        "    swapped = false;",
        "    for (int i = 0; i < n - 1; i++) {",
        "        if (arr[i] > arr[i + 1]) {",
        "            int temp = arr[i]; arr[i] = arr[i+1]; arr[i+1] = temp;",
        "            swapped = true;",
        "} while (swapped);"
    ],
    "Selection Sort": [
        "for (int i = 0; i < n - 1; i++) {",
        "    int min_idx = i;",
        "    for (int j = i + 1; j < n; j++) {",
        "        if (arr[j] < arr[min_idx]) min_idx = j;",
        "    if (min_idx != i) {",
        "        int temp = arr[i]; arr[i] = arr[min_idx]; arr[min_idx] = temp;"
    ],
    "Insertion Sort": [
        "for (int i = 1; i < n; i++) {",
        "    int key = arr[i];",
        "    int j = i - 1;",
        "    while (j >= 0 && arr[j] > key) {",
        "        arr[j + 1] = arr[j]; j--;",
        "    arr[j + 1] = key;"
    ],
    "Merge Sort": [
        "void mergeSort(int arr[], int l, int r) {",
        "    if (l < r) {",
        "        int mid = l + (r - l) / 2;",
        "        mergeSort(arr, l, mid);",
        "        mergeSort(arr, mid + 1, r);",
        "        merge(arr, l, mid, r);"
    ],
    "Quick Sort": [
        "void quickSort(int arr[], int low, int high) {",
        "    if (low < high) {",
        "        int pi = partition(arr, low, high);",
        "        quickSort(arr, low, pi - 1);",
        "        quickSort(arr, pi + 1, high);"
    ],
    "Heap Sort": [
        "buildMaxHeap(arr);",
        "for (int i = n - 1; i > 0; i--) {",
        "    int temp = arr[0]; arr[0] = arr[i]; arr[i] = temp;",
        "    heapify(arr, i, 0);"
    ]
}

ALGORITHMS_JS_CODE = {
    "Bubble Sort": [
        "do {",
        "    swapped = false;",
        "    for (let i = 0; i < n - 1; i++) {",
        "        if (arr[i] > arr[i + 1]) {",
        "            [arr[i], arr[i + 1]] = [arr[i + 1], arr[i]];",
        "            swapped = true;",
        "} while (swapped);"
    ],
    "Selection Sort": [
        "for (let i = 0; i < n - 1; i++) {",
        "    let min_idx = i;",
        "    for (let j = i + 1; j < n; j++) {",
        "        if (arr[j] < arr[min_idx]) min_idx = j;",
        "    if (min_idx !== i)",
        "        [arr[i], arr[min_idx]] = [arr[min_idx], arr[i]];"
    ],
    "Insertion Sort": [
        "for (let i = 1; i < n; i++) {",
        "    let key = arr[i];",
        "    let j = i - 1;",
        "    while (j >= 0 && arr[j] > key) {",
        "        arr[j + 1] = arr[j]; j--;",
        "    arr[j + 1] = key;"
    ],
    "Merge Sort": [
        "function mergeSort(arr, l, r) {",
        "    if (l < r) {",
        "        let mid = Math.floor((l + r) / 2);",
        "        mergeSort(arr, l, mid);",
        "        mergeSort(arr, mid + 1, r);",
        "        merge(arr, l, mid, r);"
    ],
    "Quick Sort": [
        "function quickSort(arr, low, high) {",
        "    if (low < high) {",
        "        let pi = partition(arr, low, high);",
        "        quickSort(arr, low, pi - 1);",
        "        quickSort(arr, pi + 1, high);"
    ],
    "Heap Sort": [
        "buildMaxHeap(arr);",
        "for (let i = n - 1; i > 0; i--) {",
        "    [arr[0], arr[i]] = [arr[i], arr[0]];",
        "    heapify(arr, i, 0);"
    ]
}


class MockSignal:
    def __init__(self, callback):
        self.callback = callback
    def emit(self, *args):
        self.callback(*args)
    def connect(self, callback):
        pass

class SortingWorker(QThread):
    # Signals
    # list: current array state
    # dict: highlighted indices categorized by type (compare, swap, pivot, sorted)
    # str: step description for trace banner
    # int: line index of pseudocode to highlight
    update_signal = Signal(list, dict, str, int)
    stats_signal = Signal(int, int) # comparisons, swaps
    finished_signal = Signal(bool) # completed successfully?

    def __init__(self, array, algorithm, delay):
        super().__init__()
        self.array = list(array)
        self.algorithm = algorithm
        self.delay = delay # in seconds
        self._is_running = True
        self._is_paused = False
        self.comparisons = 0
        self.swaps = 0
        self.sorted_indices = set()
        
        # Recording attributes
        self.record_mode = True
        self.recorded_frames = []
        
        # Redirect signals to record updates synchronously
        self.update_signal = MockSignal(self._record_update)
        self.stats_signal = MockSignal(self._record_stats)
        self.finished_signal = MockSignal(lambda *args: None)

    def _record_update(self, array, highlights, description, line_num):
        frame_i = "-"
        frame_j = "-"
        frame_pass = "-"
        frame_depth = "-"
        
        # 1. Try to extract i and j from highlights
        if highlights:
            if "compare" in highlights and len(highlights["compare"]) >= 2:
                frame_i = str(highlights["compare"][0])
                frame_j = str(highlights["compare"][1])
            elif "swap" in highlights and len(highlights["swap"]) >= 2:
                frame_i = str(highlights["swap"][0])
                frame_j = str(highlights["swap"][1])
            elif "pivot" in highlights and len(highlights["pivot"]) >= 1:
                frame_i = "Pivot"
                frame_j = str(highlights["pivot"][0])
                
        # 2. Extract Pass and Depth from description text
        if "Pass " in description:
            try:
                parts = description.split("Pass ")
                if len(parts) > 1:
                    num_str = "".join(c for c in parts[1].split(":")[0] if c.isdigit())
                    if num_str:
                        frame_pass = num_str
            except Exception:
                pass
                
        if "depth=" in description or "Depth " in description or "depth " in description:
            try:
                import re
                match = re.search(r'(?:depth|Depth)[=\s]?(\d+)', description)
                if match:
                    frame_depth = match.group(1)
            except Exception:
                pass
        elif self.algorithm in ["Merge Sort", "Quick Sort"]:
            active_range = highlights.get("range", None) if highlights else None
            if active_range:
                low, high = active_range
                span = high - low + 1
                n_total = len(array)
                import math
                if span < n_total and span > 0:
                    frame_depth = str(int(math.log2(n_total / span)))
                else:
                    frame_depth = "0"
            else:
                frame_depth = "-"
                
        self.recorded_frames.append({
            "array": list(array),
            "highlights": dict(highlights) if highlights else {},
            "description": description,
            "line_num": line_num,
            "comparisons": self.comparisons,
            "swaps": self.swaps,
            "i": frame_i,
            "j": frame_j,
            "pass": frame_pass,
            "depth": frame_depth
        })

    def _record_stats(self, comparisons, swaps):
        if self.recorded_frames:
            self.recorded_frames[-1]["comparisons"] = comparisons
            self.recorded_frames[-1]["swaps"] = swaps

    def set_delay(self, delay):
        self.delay = delay

    def toggle_pause(self):
        self._is_paused = not self._is_paused
        return self._is_paused

    def check_pause(self):
        while self._is_paused:
            if not self._is_running:
                break
            time.sleep(0.05)

    def run(self):
        try:
            n = len(self.array)
            if self.algorithm == "Bubble Sort":
                self.bubble_sort()
            elif self.algorithm == "Selection Sort":
                self.selection_sort()
            elif self.algorithm == "Insertion Sort":
                self.insertion_sort()
            elif self.algorithm == "Merge Sort":
                self.merge_sort(0, n - 1)
            elif self.algorithm == "Quick Sort":
                self.quick_sort(0, n - 1)
            elif self.algorithm == "Heap Sort":
                self.heap_sort()

            # Sweep completion effect: green bar sweep across the canvas
            if self._is_running:
                sweep_delay = max(0.002, min(0.015, self.delay / 5.0))
                for k in range(n + 1):
                    if not self._is_running:
                        break
                    # Highlight sorted up to index k with completion message
                    self.update_signal.emit(
                        self.array, 
                        {"sorted": list(range(k))},
                        f"Sorting completed successfully! {n} elements sorted.",
                        -1
                    )
                    time.sleep(sweep_delay)

                self.finished_signal.emit(self._is_running)
            else:
                self.finished_signal.emit(False)

        except Exception as e:
            print(f"Error in sorting worker thread: {e}")
            self.finished_signal.emit(False)

    def stop(self):
        self._is_running = False
        self._is_paused = False

    # 1. Bubble Sort
    def bubble_sort(self):
        n = len(self.array)
        for i in range(n):
            if not self._is_running:
                return
            self.check_pause()
            
            # Line 1: swapped = false
            self.update_signal.emit(
                self.array,
                {"sorted": list(self.sorted_indices)},
                f"Pass {i + 1}: Resetting swapped flag to false.",
                1
            )
            time.sleep(self.delay)

            swapped_in_pass = False
            for j in range(0, n - i - 1):
                if not self._is_running:
                    return
                self.check_pause()

                self.comparisons += 1
                val1, val2 = self.array[j], self.array[j + 1]
                
                # Line 3: if array[j] > array[j+1]
                self.update_signal.emit(
                    self.array,
                    {"compare": [j, j + 1], "sorted": list(self.sorted_indices)},
                    f"Comparing elements: is array[{j}] ({val1}) > array[{j+1}] ({val2})?",
                    3
                )
                self.stats_signal.emit(self.comparisons, self.swaps)
                time.sleep(self.delay)

                if val1 > val2:
                    self.array[j], self.array[j + 1] = self.array[j + 1], self.array[j]
                    self.swaps += 1
                    swapped_in_pass = True
                    
                    # Line 4: swap(array[j], array[j+1])
                    self.update_signal.emit(
                        self.array,
                        {"swap": [j, j + 1], "sorted": list(self.sorted_indices)},
                        f"Swapped array[{j}] ({val2}) and array[{j+1}] ({val1}) because {val1} > {val2}.",
                        4
                    )
                    self.stats_signal.emit(self.comparisons, self.swaps)
                    time.sleep(self.delay)
                    
                    # Line 5: swapped = true
                    self.update_signal.emit(
                        self.array,
                        {"swap": [j, j + 1], "sorted": list(self.sorted_indices)},
                        "Swapped occurred; setting swapped = true.",
                        5
                    )
                    time.sleep(self.delay)

            self.sorted_indices.add(n - i - 1)
            # Line 6: while swapped loop check
            self.update_signal.emit(
                self.array,
                {"sorted": list(self.sorted_indices)},
                f"Pass {i + 1} finished. Swapped occurred? {swapped_in_pass}.",
                6
            )
            time.sleep(self.delay)

    # 2. Selection Sort
    def selection_sort(self):
        n = len(self.array)
        for i in range(n):
            if not self._is_running:
                return
            self.check_pause()

            # Line 0: for i = 0 to n - 1
            self.update_signal.emit(
                self.array,
                {"sorted": list(self.sorted_indices)},
                f"Outer Loop index {i}: Placing next smallest element at index {i}.",
                0
            )
            time.sleep(self.delay)

            min_idx = i
            # Line 1: min_idx = i
            self.update_signal.emit(
                self.array,
                {"pivot": [min_idx], "sorted": list(self.sorted_indices)},
                f"Setting initial minimum index to {min_idx} (value: {self.array[min_idx]}).",
                1
            )
            time.sleep(self.delay)

            for j in range(i + 1, n):
                if not self._is_running:
                    return
                self.check_pause()

                self.comparisons += 1
                val_j = self.array[j]
                val_min = self.array[min_idx]

                # Line 3: if array[j] < array[min_idx]
                self.update_signal.emit(
                    self.array,
                    {"compare": [j], "pivot": [min_idx], "sorted": list(self.sorted_indices)},
                    f"Comparing array[{j}] ({val_j}) < array[min_idx] ({val_min})",
                    3
                )
                self.stats_signal.emit(self.comparisons, self.swaps)
                time.sleep(self.delay)

                if val_j < val_min:
                    old_min = min_idx
                    min_idx = j
                    # Line 4: min_idx = j
                    self.update_signal.emit(
                        self.array,
                        {"pivot": [min_idx], "compare": [old_min], "sorted": list(self.sorted_indices)},
                        f"Found smaller element. Updating min_idx to {min_idx} (value: {self.array[min_idx]}).",
                        4
                    )
                    time.sleep(self.delay)

            # Line 5: if min_idx != i
            self.update_signal.emit(
                self.array,
                {"pivot": [min_idx], "compare": [i], "sorted": list(self.sorted_indices)},
                f"Finished pass. Check if min_idx ({min_idx}) != outer loop index i ({i}).",
                5
            )
            time.sleep(self.delay)

            if min_idx != i:
                self.array[i], self.array[min_idx] = self.array[min_idx], self.array[i]
                self.swaps += 1
                # Line 6: swap(array[i], array[min_idx])
                self.update_signal.emit(
                    self.array,
                    {"swap": [i, min_idx], "sorted": list(self.sorted_indices)},
                    f"Swapped array[{i}] with minimum element at index {min_idx}.",
                    6
                )
                self.stats_signal.emit(self.comparisons, self.swaps)
                time.sleep(self.delay)

            self.sorted_indices.add(i)

    # 3. Insertion Sort
    def insertion_sort(self):
        n = len(self.array)
        self.sorted_indices.add(0)
        
        for i in range(1, n):
            if not self._is_running:
                return
            self.check_pause()

            # Line 0: for i = 1 to n - 1
            self.update_signal.emit(
                self.array,
                {"sorted": list(self.sorted_indices)},
                f"Outer Loop index {i}: Inserting array[{i}] into its correct position in sorted sublist.",
                0
            )
            time.sleep(self.delay)

            key = self.array[i]
            # Line 1: key = array[i]
            self.update_signal.emit(
                self.array,
                {"pivot": [i], "sorted": list(self.sorted_indices)},
                f"Setting key = {key} from index {i}.",
                1
            )
            time.sleep(self.delay)

            j = i - 1
            # Line 2: j = i - 1
            self.update_signal.emit(
                self.array,
                {"pivot": [i], "compare": [max(0, j)], "sorted": list(self.sorted_indices)},
                f"Initialize comparison pointer j = i - 1 ({j}).",
                2
            )
            time.sleep(self.delay)

            while j >= 0:
                if not self._is_running:
                    return
                self.check_pause()

                self.comparisons += 1
                val_j = self.array[j]

                # Line 3: while j >= 0 and array[j] > key
                self.update_signal.emit(
                    self.array,
                    {"compare": [j], "pivot": [i], "sorted": list(self.sorted_indices)},
                    f"Checking if sorted element array[{j}] ({val_j}) > key ({key})?",
                    3
                )
                self.stats_signal.emit(self.comparisons, self.swaps)
                time.sleep(self.delay)

                if val_j > key:
                    self.array[j + 1] = val_j
                    self.swaps += 1
                    
                    # Line 4: array[j+1] = array[j]
                    self.update_signal.emit(
                        self.array,
                        {"swap": [j, j + 1], "sorted": list(self.sorted_indices)},
                        f"Shifted array[{j}] ({val_j}) right to index {j+1}.",
                        4
                    )
                    self.stats_signal.emit(self.comparisons, self.swaps)
                    time.sleep(self.delay)

                    j -= 1
                    # Line 5: j = j - 1
                    self.update_signal.emit(
                        self.array,
                        {"sorted": list(self.sorted_indices)},
                        f"Decremented pointer j to {j}.",
                        5
                    )
                    time.sleep(self.delay)
                else:
                    break

            self.array[j + 1] = key
            self.swaps += 1
            # Line 6: array[j+1] = key
            self.update_signal.emit(
                self.array,
                {"swap": [j + 1], "sorted": list(self.sorted_indices)},
                f"Inserted key ({key}) at index {j+1}.",
                6
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)

            for k in range(i + 1):
                self.sorted_indices.add(k)

    # 4. Merge Sort
    def merge_sort(self, l, r):
        if not self._is_running:
            return

        # Line 1: if l < r
        self.update_signal.emit(
            self.array,
            {"sorted": list(self.sorted_indices), "range": [l, r]},
            f"MergeSort range check: index l ({l}) < index r ({r})?",
            1
        )
        time.sleep(self.delay)

        if l < r:
            mid = (l + r) // 2
            # Line 2: mid = (l + r) / 2
            self.update_signal.emit(
                self.array,
                {"sorted": list(self.sorted_indices), "range": [l, r]},
                f"Calculated mid-point index: {mid} (value: {self.array[mid]}).",
                2
            )
            time.sleep(self.delay)

            # Line 3: mergeSort(l, mid)
            self.update_signal.emit(
                self.array,
                {"sorted": list(self.sorted_indices), "range": [l, mid]},
                f"Recursively calling mergeSort for left half: [{l} to {mid}].",
                3
            )
            time.sleep(self.delay)
            self.merge_sort(l, mid)

            if not self._is_running:
                return

            # Line 4: mergeSort(mid + 1, r)
            self.update_signal.emit(
                self.array,
                {"sorted": list(self.sorted_indices), "range": [mid + 1, r]},
                f"Recursively calling mergeSort for right half: [{mid+1} to {r}].",
                4
            )
            time.sleep(self.delay)
            self.merge_sort(mid + 1, r)

            if not self._is_running:
                return

            # Line 5: merge(l, mid, r)
            self.update_signal.emit(
                self.array,
                {"sorted": list(self.sorted_indices), "range": [l, r]},
                f"Merging sub-arrays [{l}..{mid}] and [{mid+1}..{r}].",
                5
            )
            time.sleep(self.delay)
            self.merge(l, mid, r)

    def merge(self, l, mid, r):
        left_part = self.array[l:mid+1]
        right_part = self.array[mid+1:r+1]

        i = 0
        j = 0
        k = l

        # Initialize or clear aux_array state
        if not hasattr(self, 'aux_array') or self.aux_array is None:
            self.aux_array = [None] * len(self.array)
        else:
            # Clear range we are about to merge
            for idx in range(l, r + 1):
                self.aux_array[idx] = None

        while i < len(left_part) and j < len(right_part):
            if not self._is_running:
                return
            self.check_pause()

            self.comparisons += 1
            val_l = left_part[i]
            val_r = right_part[j]

            # Line 5: compare left and right elements
            self.update_signal.emit(
                self.array,
                {
                    "compare": [l + i, mid + 1 + j],
                    "range": [l, r],
                    "left_sub": list(range(l, mid + 1)),
                    "right_sub": list(range(mid + 1, r + 1)),
                    "sorted": list(self.sorted_indices),
                    "aux_array": list(self.aux_array)
                },
                f"Merge: Comparing left[{i}] ({val_l}) and right[{j}] ({val_r}).",
                5
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)

            if val_l <= val_r:
                chosen_val = val_l
                i += 1
            else:
                chosen_val = val_r
                j += 1

            # Place chosen element into auxiliary array
            self.aux_array[k] = chosen_val
            self.swaps += 1
            self.update_signal.emit(
                self.array,
                {
                    "compare": [k],
                    "range": [l, r],
                    "left_sub": list(range(l, mid + 1)),
                    "right_sub": list(range(mid + 1, r + 1)),
                    "sorted": list(self.sorted_indices),
                    "aux_array": list(self.aux_array),
                    "aux_active": [k]
                },
                f"Merge: Wrote smaller element ({chosen_val}) to auxiliary buffer at index {k}.",
                5
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)
            k += 1

        while i < len(left_part):
            if not self._is_running:
                return
            self.check_pause()

            self.aux_array[k] = left_part[i]
            self.swaps += 1
            self.update_signal.emit(
                self.array,
                {
                    "range": [l, r],
                    "left_sub": list(range(l, mid + 1)),
                    "right_sub": list(range(mid + 1, r + 1)),
                    "sorted": list(self.sorted_indices),
                    "aux_array": list(self.aux_array),
                    "aux_active": [k]
                },
                f"Merge: Copying remaining left elements. Wrote {left_part[i]} to auxiliary buffer at index {k}.",
                5
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)
            i += 1
            k += 1

        while j < len(right_part):
            if not self._is_running:
                return
            self.check_pause()

            self.aux_array[k] = right_part[j]
            self.swaps += 1
            self.update_signal.emit(
                self.array,
                {
                    "range": [l, r],
                    "left_sub": list(range(l, mid + 1)),
                    "right_sub": list(range(mid + 1, r + 1)),
                    "sorted": list(self.sorted_indices),
                    "aux_array": list(self.aux_array),
                    "aux_active": [k]
                },
                f"Merge: Copying remaining right elements. Wrote {right_part[j]} to auxiliary buffer at index {k}.",
                5
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)
            j += 1
            k += 1

        # Now, copy back from aux_array to main array
        for idx in range(l, r + 1):
            if not self._is_running:
                return
            self.check_pause()

            self.array[idx] = self.aux_array[idx]
            self.aux_array[idx] = None  # Clear slot in buffer on write-back
            
            self.swaps += 1
            self.sorted_indices.add(idx)  # Subarray range is now sorted
            self.update_signal.emit(
                self.array,
                {
                    "swap": [idx],
                    "range": [l, r],
                    "sorted": list(self.sorted_indices),
                    "aux_array": list(self.aux_array)
                },
                f"Merge: Copied element {self.array[idx]} from auxiliary buffer back to original array at index {idx}.",
                5
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)

    # 5. Quick Sort
    def quick_sort(self, low, high):
        if not self._is_running:
            return

        # Line 1: if low < high
        self.update_signal.emit(
            self.array,
            {"sorted": list(self.sorted_indices), "range": [low, high]},
            f"Quicksort range check: index low ({low}) < index high ({high})?",
            1
        )
        time.sleep(self.delay)

        if low < high:
            # Line 2: pi = partition(array, low, high)
            self.update_signal.emit(
                self.array,
                {"sorted": list(self.sorted_indices), "range": [low, high]},
                f"Partitioning range [{low} to {high}] around pivot element array[{high}] ({self.array[high]}).",
                2
            )
            time.sleep(self.delay)

            pi = self.partition(low, high)
            if not self._is_running:
                return

            self.sorted_indices.add(pi)

            # Line 3: quickSort(low, pi - 1)
            self.update_signal.emit(
                self.array,
                {"sorted": list(self.sorted_indices), "range": [low, pi - 1]},
                f"Recursively calling quickSort for left partition: [{low} to {pi - 1}].",
                3
            )
            time.sleep(self.delay)
            self.quick_sort(low, pi - 1)

            if not self._is_running:
                return

            # Line 4: quickSort(pi + 1, high)
            self.update_signal.emit(
                self.array,
                {"sorted": list(self.sorted_indices), "range": [pi + 1, high]},
                f"Recursively calling quickSort for right partition: [{pi + 1} to {high}].",
                4
            )
            time.sleep(self.delay)
            self.quick_sort(pi + 1, high)

    def partition(self, low, high):
        pivot = self.array[high]
        i = low - 1

        for j in range(low, high):
            if not self._is_running:
                return low
            self.check_pause()

            self.comparisons += 1
            val_j = self.array[j]

            # Smaller/larger classification
            smaller_indices = list(range(low, i + 1))
            larger_indices = list(range(i + 1, j))

            # Line 2: partition steps
            self.update_signal.emit(
                self.array,
                {
                    "compare": [j],
                    "pivot": [high],
                    "range": [low, high],
                    "smaller": smaller_indices,
                    "larger": larger_indices,
                    "sorted": list(self.sorted_indices)
                },
                f"Partition: Comparing array[{j}] ({val_j}) < pivot ({pivot}).",
                2
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)

            if val_j < pivot:
                i += 1
                self.array[i], self.array[j] = self.array[j], self.array[i]
                self.swaps += 1
                
                # Update smaller/larger lists post-swap
                smaller_indices = list(range(low, i + 1))
                larger_indices = list(range(i + 1, j + 1))
                
                self.update_signal.emit(
                    self.array,
                    {
                        "swap": [i, j],
                        "pivot": [high],
                        "range": [low, high],
                        "smaller": smaller_indices,
                        "larger": larger_indices,
                        "sorted": list(self.sorted_indices)
                    },
                    f"Partition: Swapped index {i} and index {j} ({val_j} < {pivot}).",
                    2
                )
                self.stats_signal.emit(self.comparisons, self.swaps)
                time.sleep(self.delay)

        self.array[i + 1], self.array[high] = self.array[high], self.array[i + 1]
        self.swaps += 1
        
        # Finished partitioning - update lists
        smaller_indices = list(range(low, i + 1))
        larger_indices = list(range(i + 1, high))
        
        self.update_signal.emit(
            self.array,
            {
                "swap": [i + 1, high],
                "range": [low, high],
                "smaller": smaller_indices,
                "larger": larger_indices,
                "sorted": list(self.sorted_indices)
            },
            f"Partition: Swapped pivot to its final sorted index {i + 1}.",
            2
        )
        self.stats_signal.emit(self.comparisons, self.swaps)
        time.sleep(self.delay)

        return i + 1


    # 6. Heap Sort
    def heap_sort(self):
        n = len(self.array)

        # Line 0: buildMaxHeap(array)
        self.update_signal.emit(
            self.array,
            {"sorted": list(self.sorted_indices)},
            "Building Max Heap structure from initial array elements.",
            0
        )
        time.sleep(self.delay)

        for i in range(n // 2 - 1, -1, -1):
            if not self._is_running:
                return
            self.heapify(n, i)

        for i in range(n - 1, 0, -1):
            if not self._is_running:
                return
            self.check_pause()

            # Line 2: swap(array[0], array[i])
            val_0 = self.array[0]
            val_i = self.array[i]
            self.array[i], self.array[0] = self.array[0], self.array[i]
            self.swaps += 1
            
            self.update_signal.emit(
                self.array,
                {"swap": [0, i], "sorted": list(self.sorted_indices)},
                f"Swap: Extracted root array[0] ({val_0}) with last heap index {i} ({val_i}).",
                2
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)

            self.sorted_indices.add(i)

            # Line 3: heapify(array, 0, i)
            self.update_signal.emit(
                self.array,
                {"sorted": list(self.sorted_indices)},
                f"Re-heapifying remaining {i} unsorted elements.",
                3
            )
            time.sleep(self.delay)
            self.heapify(i, 0)

        self.sorted_indices.add(0)

    def heapify(self, n, i):
        largest = i
        l = 2 * i + 1
        r = 2 * i + 2

        if l < n:
            self.check_pause()
            self.comparisons += 1
            val_l = self.array[l]
            val_lar = self.array[largest]

            self.update_signal.emit(
                self.array,
                {"compare": [l, largest], "sorted": list(self.sorted_indices)},
                f"Heapify: Checking if left child[{l}] ({val_l}) > parent[{largest}] ({val_lar}).",
                3
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)
            
            if self.array[l] > self.array[largest]:
                largest = l

        if r < n:
            self.check_pause()
            self.comparisons += 1
            val_r = self.array[r]
            val_lar = self.array[largest]

            self.update_signal.emit(
                self.array,
                {"compare": [r, largest], "sorted": list(self.sorted_indices)},
                f"Heapify: Checking if right child[{r}] ({val_r}) > current largest[{largest}] ({val_lar}).",
                3
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)
            
            if self.array[r] > self.array[largest]:
                largest = r

        if largest != i:
            self.check_pause()
            val_i = self.array[i]
            val_lar = self.array[largest]

            self.array[i], self.array[largest] = self.array[largest], self.array[i]
            self.swaps += 1
            
            self.update_signal.emit(
                self.array,
                {"swap": [i, largest], "sorted": list(self.sorted_indices)},
                f"Heapify: Swapped parent[{i}] ({val_i}) with child[{largest}] ({val_lar}) to restore heap property.",
                3
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)

            self.heapify(n, largest)
