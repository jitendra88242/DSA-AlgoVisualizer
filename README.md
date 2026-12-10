# DSA Algorithm Visualizer

An interactive desktop GUI application built with **Python** and **PyQt** to visualize Data Structures and Algorithms in real time. Designed to make learning array manipulations and sorting mechanics intuitive through step-by-step visual animations.

---

## Features

- **Array Operations Visualizer:** Step-by-step visual execution of core array operations (insertion, deletion, traversal, and searching).
- **Sorting Algorithms Visualizer:** Real-time animated comparisons and swaps for classic sorting algorithms.
- **Interactive Controls:** Adjust execution speed, array size, and input datasets dynamically.
- **Modern Dark Theme UI:** Clean desktop interface with a dedicated landing page and responsive visualization canvas.
- **Modular Architecture:** Extensible design allowing easy integration of new algorithms (see `ADDING_ALGORITHMS.md`).

---

## Tech Stack

- **Language:** Python 3
- **GUI Framework:** PyQt5 / Qt Designer (`.ui`)
- **Concurrency:** Multi-threaded worker architecture (`array_worker.py`, `sorting_worker.py`) for smooth UI rendering

---

## Project Structure

```text
DSA-AlgoVisualizer/
├── main.py                  # Application entry point
├── landing_page.py          # Initial welcome & navigation screen
├── main_window.ui           # Qt Designer UI layout
├── visualizer_widget.py     # Custom rendering widget for animations
├── array_worker.py          # Background worker for array operations
├── sorting_worker.py        # Background worker for sorting algorithms
└── ADDING_ALGORITHMS.md     # Guide for adding new algorithms
```
## Screenshots

### 1. Landing Page
<img width="1912" height="992" alt="Screenshot 2026-12-10 153912" src="https://github.com/user-attachments/assets/5cb4ec63-c322-4d34-bdfe-938122a7946b" />

### 2. Array Operations Visualizer
<img width="1917" height="987" alt="Screenshot 2026-12-10 153939" src="https://github.com/user-attachments/assets/5f2ba4f3-ab3f-4cd2-9767-c4a0d061d8c5" />


### 3. Sorting Algorithms Visualizer
<img width="1917" height="975" alt="Screenshot 2026-12-10 153957" src="https://github.com/user-attachments/assets/ce72ca6c-6dfd-49f3-ab4b-b0dbb5beb66b" />

