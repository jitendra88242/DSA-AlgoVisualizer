import time
from PySide6.QtCore import QThread, Signal

# Trace-code dictionaries for all array operations in diverse programming languages
ARRAY_OPS_CODE = {
    "Array Traversal": [
        "for i = 0 to n - 1",
        "  visit(array[i])"
    ],
    "Array Insert": [
        "for j = n - 1 down to index",
        "  array[j + 1] = array[j]",
        "array[index] = value"
    ],
    "Array Delete": [
        "for j = index to n - 2",
        "  array[j] = array[j + 1]",
        "remove last element"
    ],
    "Array Search": [
        "for i = 0 to n - 1",
        "  if array[i] == value",
        "    return i",
        "return -1"
    ],
    "Array Update": [
        "array[index] = newValue"
    ],
    "Array Reverse": [
        "start = 0, end = n - 1",
        "while start < end",
        "  swap(array[start], array[end])",
        "  start++, end--"
    ]
}

ARRAY_OPS_CPP_CODE = {
    "Array Traversal": [
        "for (int i = 0; i < n; i++) {",
        "  visit(arr[i]);",
        "}"
    ],
    "Array Insert": [
        "for (int j = n - 1; j >= index; j--) {",
        "  arr[j + 1] = arr[j];",
        "}",
        "arr[index] = value;",
        "n++;"
    ],
    "Array Delete": [
        "for (int j = index; j < n - 1; j++) {",
        "  arr[j] = arr[j + 1];",
        "}",
        "n--;"
    ],
    "Array Search": [
        "for (int i = 0; i < n; i++) {",
        "  if (arr[i] == value)",
        "    return i;",
        "}",
        "return -1;"
    ],
    "Array Update": [
        "arr[index] = newValue;"
    ],
    "Array Reverse": [
        "int start = 0, end = n - 1;",
        "while (start < end) {",
        "  swap(arr[start], arr[end]);",
        "  start++; end--;",
        "}"
    ]
}

ARRAY_OPS_PY_CODE = {
    "Array Traversal": [
        "for i in range(len(arr)):",
        "    visit(arr[i])"
    ],
    "Array Insert": [
        "arr.append(None)",
        "for j in range(len(arr) - 1, index, -1):",
        "    arr[j] = arr[j - 1]",
        "arr[index] = value"
    ],
    "Array Delete": [
        "for j in range(index, len(arr) - 1):",
        "    arr[j] = arr[j + 1]",
        "arr.pop()"
    ],
    "Array Search": [
        "for i in range(len(arr)):",
        "    if arr[i] == value:",
        "        return i",
        "return -1"
    ],
    "Array Update": [
        "arr[index] = newValue"
    ],
    "Array Reverse": [
        "start, end = 0, len(arr) - 1",
        "while start < end:",
        "    arr[start], arr[end] = arr[end], arr[start]",
        "    start += 1",
        "    end -= 1"
    ]
}

ARRAY_OPS_JAVA_CODE = {
    "Array Traversal": [
        "for (int i = 0; i < n; i++) {",
        "    visit(arr[i]);",
        "}"
    ],
    "Array Insert": [
        "for (int j = n - 1; j >= index; j--) {",
        "    arr[j + 1] = arr[j];",
        "}",
        "arr[index] = value;"
    ],
    "Array Delete": [
        "for (int j = index; j < n - 1; j++) {",
        "    arr[j] = arr[j + 1];",
        "}"
    ],
    "Array Search": [
        "for (int i = 0; i < n; i++) {",
        "    if (arr[i] == value) return i;",
        "}",
        "return -1;"
    ],
    "Array Update": [
        "arr[index] = newValue;"
    ],
    "Array Reverse": [
        "int start = 0, end = n - 1;",
        "while (start < end) {",
        "    int temp = arr[start]; arr[start] = arr[end]; arr[end] = temp;",
        "    start++; end--;",
        "}"
    ]
}

ARRAY_OPS_JS_CODE = {
    "Array Traversal": [
        "for (let i = 0; i < n; i++) {",
        "    visit(arr[i]);",
        "}"
    ],
    "Array Insert": [
        "for (let j = n - 1; j >= index; j--) {",
        "    arr[j + 1] = arr[j];",
        "}",
        "arr[index] = value;"
    ],
    "Array Delete": [
        "for (let j = index; j < n - 1; j++) {",
        "    arr[j] = arr[j + 1];",
        "}",
        "arr.length--;"
    ],
    "Array Search": [
        "for (let i = 0; i < arr.length; i++) {",
        "    if (arr[i] === value) return i;",
        "}",
        "return -1;"
    ],
    "Array Update": [
        "arr[index] = newValue;"
    ],
    "Array Reverse": [
        "let start = 0, end = arr.length - 1;",
        "while (start < end) {",
        "    [arr[start], arr[end]] = [arr[end], arr[start]];",
        "    start++; end--;",
        "}"
    ]
}

class MockSignal:
    def __init__(self, callback):
        self.callback = callback
    def emit(self, *args):
        self.callback(*args)
    def connect(self, callback):
        pass

class ArrayWorker(QThread):
    # Signals matching SortingWorker
    update_signal = Signal(list, dict, str, int)
    stats_signal = Signal(int, int) # comparisons, swaps
    finished_signal = Signal(bool)

    def __init__(self, array, operation, param_str, delay=0):
        super().__init__()
        self.array = list(array)
        self.operation = operation
        self.param_str = param_str
        self.delay = delay
        self._is_running = True
        self._is_paused = False
        self.comparisons = 0
        self.swaps = 0
        
        # State variables for educational variable trace panel
        self.i_var = "-"
        self.j_var = "-"
        self.pass_var = "-"
        self.depth_var = "-"
        
        self.record_mode = True
        self.recorded_frames = []
        
        self.update_signal = MockSignal(self._record_update)
        self.stats_signal = MockSignal(self._record_stats)
        self.finished_signal = MockSignal(lambda *args: None)

    def _record_update(self, array, highlights, description, line_num):
        self.recorded_frames.append({
            "array": list(array),
            "highlights": dict(highlights) if highlights else {},
            "description": description,
            "line_num": line_num,
            "comparisons": self.comparisons,
            "swaps": self.swaps,
            "i": str(self.i_var),
            "j": str(self.j_var),
            "pass": str(self.pass_var),
            "depth": str(self.depth_var)
        })

    def _record_stats(self, comparisons, swaps):
        if self.recorded_frames:
            self.recorded_frames[-1]["comparisons"] = comparisons
            self.recorded_frames[-1]["swaps"] = swaps

    def run(self):
        try:
            if self.operation == "Array Traversal":
                self.array_traversal()
            elif self.operation == "Array Insert":
                self.array_insert()
            elif self.operation == "Array Delete":
                self.array_delete()
            elif self.operation == "Array Search":
                self.array_search()
            elif self.operation == "Array Update":
                self.array_update()
            elif self.operation == "Array Reverse":
                self.array_reverse()
                
            self.finished_signal.emit(self._is_running)
        except Exception as e:
            print(f"Error in array worker thread: {e}")
            self.finished_signal.emit(False)

    def array_traversal(self):
        n = len(self.array)
        visited = []

        self.update_signal.emit(
            self.array,
            {},
            f"Traversal started. Total elements to visit: {n}.",
            0
        )
        time.sleep(self.delay)

        for i in range(n):
            if not self._is_running:
                return

            self.i_var = i

            self.update_signal.emit(
                self.array,
                {"compare": [i], "sorted": visited.copy()},
                f"Step {i + 1}: Pointer moved to index {i}. Current value = {self.array[i]}.",
                1
            )
            time.sleep(self.delay)

            visited.append(i)

            self.update_signal.emit(
                self.array,
                {"sorted": visited.copy()},
                f"Visited index {i}. Traversed so far: {len(visited)}/{n} elements.",
                1
            )
            time.sleep(self.delay)

        self.i_var = "-"
        self.update_signal.emit(
            self.array,
            {"sorted": list(range(n))},
            f"Traversal complete. All {n} elements were visited from left to right.",
            -1
        )

    def array_insert(self):
        # Parse params
        try:
            parts = self.param_str.split(",")
            idx = int(parts[0].strip())
            val = int(parts[1].strip())
        except Exception:
            # Fallback if unvalidated (should not happen since we validate in main.py)
            idx = 0
            val = 99

        n = len(self.array)
        # Create a new slot at the end of the array, represented by a placeholder or 0
        self.array.append(0)
        self.update_signal.emit(
            self.array,
            {"pivot": [n]},
            f"Inserting {val} at index {idx}. Expanded array size to {n+1} with a placeholder at index {n}.",
            -1
        )
        time.sleep(self.delay)

        # Shift elements right
        for j in range(n, idx, -1):
            if not self._is_running:
                return
            self.j_var = j
            self.array[j] = self.array[j - 1]
            self.swaps += 1
            
            # Highlight compare j and j-1
            self.update_signal.emit(
                self.array,
                {"compare": [j - 1], "swap": [j]},
                f"Shifting element {self.array[j]} right from index {j-1} to index {j}.",
                0
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)
            
            self.update_signal.emit(
                self.array,
                {"swap": [j]},
                f"Shifted element to index {j}.",
                1
            )
            time.sleep(self.delay)

        # Place the new value at index
        if not self._is_running:
            return
        self.j_var = "-"
        self.array[idx] = val
        self.swaps += 1
        
        self.update_signal.emit(
            self.array,
            {"sorted": [idx]},
            f"Placed new value {val} at target index {idx}.",
            2
        )
        self.stats_signal.emit(self.comparisons, self.swaps)
        time.sleep(self.delay)
        
        # Complete
        self.update_signal.emit(
            self.array,
            {"sorted": list(range(len(self.array)))},
            f"Insertion complete. New item {val} inserted at index {idx}.",
            -1
        )

    def array_delete(self):
        try:
            idx = int(self.param_str.strip())
        except Exception:
            idx = 0

        n = len(self.array)
        if idx >= n or idx < 0:
            return

        self.update_signal.emit(
            self.array,
            {"swap": [idx]},
            f"Deleting element at index {idx} (value: {self.array[idx]}).",
            -1
        )
        time.sleep(self.delay)

        # Shift elements left
        for j in range(idx, n - 1):
            if not self._is_running:
                return
            self.j_var = j
            self.array[j] = self.array[j + 1]
            self.swaps += 1
            
            self.update_signal.emit(
                self.array,
                {"compare": [j + 1], "swap": [j]},
                f"Shifting element {self.array[j]} left from index {j+1} to index {j}.",
                0
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)
            
            self.update_signal.emit(
                self.array,
                {"swap": [j]},
                f"Shifted element to index {j}.",
                1
            )
            time.sleep(self.delay)

        # Remove the final duplicate slot
        if not self._is_running:
            return
        self.j_var = "-"
        self.array.pop()
        
        self.update_signal.emit(
            self.array,
            {},
            "Removed duplicate element at the end of the array.",
            2
        )
        time.sleep(self.delay)
        
        self.update_signal.emit(
            self.array,
            {"sorted": list(range(len(self.array)))},
            f"Deletion complete. Element at original index {idx} removed.",
            -1
        )

    def array_search(self):
        try:
            val = int(self.param_str.strip())
        except Exception:
            val = 0

        n = len(self.array)
        found_idx = -1
        checked = []

        self.update_signal.emit(
            self.array,
            {},
            f"Linear search started for target value {val}.",
            0
        )
        time.sleep(self.delay)

        for i in range(n):
            if not self._is_running:
                return

            self.i_var = i
            self.comparisons += 1

            self.update_signal.emit(
                self.array,
                {"compare": [i], "sorted": checked.copy()},
                f"Checking index {i}: current value = {self.array[i]}, target = {val}.",
                1
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)

            if self.array[i] == val:
                found_idx = i
                self.update_signal.emit(
                    self.array,
                    {"sorted": checked.copy(), "swap": [i]},
                    f"Target found at index {i}. Value {self.array[i]} matches {val}.",
                    2
                )
                time.sleep(self.delay)

                self.update_signal.emit(
                    self.array,
                    {"sorted": checked.copy(), "swap": [i]},
                    f"Search complete. Returning index {i}.",
                    2
                )
                time.sleep(self.delay)
                break
            else:
                checked.append(i)
                self.update_signal.emit(
                    self.array,
                    {"sorted": checked.copy()},
                    f"No match at index {i}. Marking index {i} as checked and moving ahead.",
                    1
                )
                time.sleep(self.delay)

        self.i_var = "-"
        if found_idx == -1:
            self.update_signal.emit(
                self.array,
                {"sorted": checked.copy()},
                f"Search complete. Target value {val} was not found in the array.",
                3
            )
        else:
            self.update_signal.emit(
                self.array,
                {"sorted": checked.copy(), "swap": [found_idx]},
                f"Final result: value {val} exists at index {found_idx}.",
                -1
            )

    def array_update(self):
        try:
            parts = self.param_str.split(",")
            idx = int(parts[0].strip())
            val = int(parts[1].strip())
        except Exception:
            idx = 0
            val = 99

        if idx < 0 or idx >= len(self.array):
            return

        old_val = self.array[idx]
        self.update_signal.emit(
            self.array,
            {"compare": [idx]},
            f"Preparing to update element at index {idx} (old value: {old_val}) to new value {val}.",
            -1
        )
        time.sleep(self.delay)

        self.array[idx] = val
        self.swaps += 1
        
        self.update_signal.emit(
            self.array,
            {"sorted": [idx]},
            f"Updated index {idx} to {val}.",
            0
        )
        self.stats_signal.emit(self.comparisons, self.swaps)
        time.sleep(self.delay)
        
        self.update_signal.emit(
            self.array,
            {"sorted": list(range(len(self.array)))},
            f"Update complete. Value at index {idx} is now {val}.",
            -1
        )

    def array_reverse(self):
        n = len(self.array)
        start = 0
        end = n - 1

        self.update_signal.emit(
            self.array,
            {},
            f"Reverse operation started. Two pointers initialized: left = {start}, right = {end}.",
            0
        )
        time.sleep(self.delay)

        while start < end:
            if not self._is_running:
                return

            self.i_var = start
            self.j_var = end

            self.update_signal.emit(
                self.array,
                {"compare": [start, end]},
                f"Comparing boundary positions: left index {start} (value {self.array[start]}) and right index {end} (value {self.array[end]}).",
                1
            )
            time.sleep(self.delay)

            self.array[start], self.array[end] = self.array[end], self.array[start]
            self.swaps += 1

            self.update_signal.emit(
                self.array,
                {"swap": [start, end]},
                    f"Swapped values at index {start} and {end}.",
                2
            )
            self.stats_signal.emit(self.comparisons, self.swaps)
            time.sleep(self.delay)

            start += 1
            end -= 1

            fixed_left = list(range(start))
            fixed_right = list(range(end + 1, n))

            self.update_signal.emit(
                self.array,
                {"sorted": fixed_left + fixed_right},
                f"Pointers moved inward -> left = {start}, right = {end}. Outer section is now reversed.",
                3
            )
            time.sleep(self.delay)

        self.i_var = "-"
        self.j_var = "-"
        self.update_signal.emit(
            self.array,
            {"sorted": list(range(n))},
            "Reverse complete. Entire array has been reversed using two-pointer swapping.",
            -1
        )