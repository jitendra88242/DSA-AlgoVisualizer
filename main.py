import sys
import random
import time
from PySide6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, QMessageBox, QStackedWidget, QPushButton, QSizePolicy, QFrame, QSlider, QWidget, QTabWidget, QScrollArea, QGridLayout, QLabel, QComboBox
from PySide6.QtCore import QFile, QTimer, Qt, QPropertyAnimation, QEasingCurve
from PySide6.QtUiTools import QUiLoader

from visualizer_widget import VisualizerWidget
from sorting_worker import SortingWorker, ALGORITHMS_CODE, ALGORITHMS_CPP_CODE, ALGORITHMS_PY_CODE, ALGORITHMS_JAVA_CODE, ALGORITHMS_JS_CODE
from array_worker import ArrayWorker, ARRAY_OPS_CODE, ARRAY_OPS_CPP_CODE, ARRAY_OPS_PY_CODE, ARRAY_OPS_JAVA_CODE, ARRAY_OPS_JS_CODE
from landing_page import LandingPageWidget

ALGORITHMS_INFO = {
    "Bubble Sort": {
        "desc": "A simple comparison-based sorting algorithm that repeatedly steps through the list, compares adjacent elements, and swaps them if they are in the wrong order.",
        "best": "O(N) (optimized)",
        "avg": "O(N²)",
        "worst": "O(N²)",
        "space": "O(1) Auxiliary",
        "stable": "Yes",
        "inplace": "Yes",
        "recursive": "No",
        "apps": "Educational settings, computer graphics (detecting small errors in nearly sorted lists).",
        "pros": "Simple to implement, O(N) best case, stable, sorts in-place.",
        "cons": "Highly inefficient O(N²) for large data, does way too many writes."
    },
    "Selection Sort": {
        "desc": "An in-place comparison sort that divides the input list into a sorted sublist and an unsorted sublist. It repeatedly finds the minimum element from the unsorted sublist and moves it to the beginning.",
        "best": "O(N²)",
        "avg": "O(N²)",
        "worst": "O(N²)",
        "space": "O(1) Auxiliary",
        "stable": "No",
        "inplace": "Yes",
        "recursive": "No",
        "apps": "Systems where memory writes are extremely expensive (since it makes at most O(N) swaps).",
        "pros": "Easy to implement, low memory writes (max O(N) swaps), in-place.",
        "cons": "Inefficient O(N²) average and worst cases, not stable."
    },
    "Insertion Sort": {
        "desc": "A simple sorting algorithm that builds the final sorted array one element at a time by comparing elements and inserting them into their correct position relative to the sorted prefix.",
        "best": "O(N)",
        "avg": "O(N²)",
        "worst": "O(N²)",
        "space": "O(1) Auxiliary",
        "stable": "Yes",
        "inplace": "Yes",
        "recursive": "No",
        "apps": "Online sorting (sorting data as it arrives), small arrays, or as a sub-routine in Hybrid algorithms like Timsort.",
        "pros": "Efficient for small datasets, adaptive (O(N) for nearly sorted data), stable, online.",
        "cons": "O(N²) complexity is slow for large arrays."
    },
    "Merge Sort": {
        "desc": "A divide-and-conquer algorithm that recursively splits the array into halves, sorts them, and merges the sorted halves back together.",
        "best": "O(N log N)",
        "avg": "O(N log N)",
        "worst": "O(N log N)",
        "space": "O(N) Auxiliary",
        "stable": "Yes",
        "inplace": "No",
        "recursive": "Yes",
        "apps": "External sorting (very large files), linked list sorting, databases.",
        "pros": "Guaranteed O(N log N) worst-case time, stable, highly parallelizable.",
        "cons": "Requires O(N) extra helper memory, not in-place."
    },
    "Quick Sort": {
        "desc": "A highly efficient divide-and-conquer sorting algorithm. It picks an element as a pivot, partitions the array around it such that elements smaller than the pivot go to the left and larger elements go to the right, and recursively sorts the partitions.",
        "best": "O(N log N)",
        "avg": "O(N log N)",
        "worst": "O(N²) (highly rare)",
        "space": "O(log N) Call Stack",
        "stable": "No",
        "inplace": "Yes",
        "recursive": "Yes",
        "apps": "General-purpose language library sorts (like Dual-Pivot Quicksort in Java), systems programming.",
        "pros": "Very fast average case, cache-friendly, sorts in-place with low overhead.",
        "cons": "Worst case is O(N²) if pivot selection is poor, unstable."
    },
    "Heap Sort": {
        "desc": "A comparison-based sorting algorithm that uses a Binary Heap data structure to find the maximum element, swaps it to the end of the array, and reconstructs the heap.",
        "best": "O(N log N)",
        "avg": "O(N log N)",
        "worst": "O(N log N)",
        "space": "O(1) Auxiliary",
        "stable": "No",
        "inplace": "Yes",
        "recursive": "No",
        "apps": "Embedded systems with memory constraints where O(N log N) worst-case is strictly required.",
        "pros": "O(N log N) guaranteed runtime, in-place, memory-efficient.",
        "cons": "Unstable, poor cache locality compared to Quick Sort."
    },
    "Array Traversal": {
        "desc": "Iterating through every element of the array sequentially from start to end.",
        "best": "O(N)",
        "avg": "O(N)",
        "worst": "O(N)",
        "space": "O(1) Auxiliary",
        "stable": "Yes",
        "inplace": "Yes",
        "recursive": "No",
        "apps": "Printing elements, searching, calculating metrics.",
        "pros": "Simple, ensures every element is visited exactly once.",
        "cons": "Inefficient for large arrays compared to direct indexing."
    },
    "Array Insert": {
        "desc": "Inserting a new element at a specific index, shifting all subsequent elements to the right.",
        "best": "O(1) (at end)",
        "avg": "O(N)",
        "worst": "O(N) (at start)",
        "space": "O(1) Auxiliary",
        "stable": "Yes",
        "inplace": "Yes",
        "recursive": "No",
        "apps": "Adding elements to dynamic lists, ordered arrays.",
        "pros": "Maintains element order.",
        "cons": "Requires shifting elements in contiguous memory."
    },
    "Array Delete": {
        "desc": "Deleting an element at a specific index, shifting all subsequent elements to the left.",
        "best": "O(1) (at end)",
        "avg": "O(N)",
        "worst": "O(N) (at start)",
        "space": "O(1) Auxiliary",
        "stable": "Yes",
        "inplace": "Yes",
        "recursive": "No",
        "apps": "Removing elements from lists/vectors.",
        "pros": "Recovers memory space immediately.",
        "cons": "Expensive shifting overhead."
    },
    "Array Search": {
        "desc": "Searching for a target value sequentially from start to end (Linear Search).",
        "best": "O(1)",
        "avg": "O(N)",
        "worst": "O(N)",
        "space": "O(1) Auxiliary",
        "stable": "Yes",
        "inplace": "Yes",
        "recursive": "No",
        "apps": "Finding elements in an unsorted list.",
        "pros": "No sorting requirement, easy implementation.",
        "cons": "Linear search is slow for large datasets."
    },
    "Array Update": {
        "desc": "Modifying the value of an element at a specific index.",
        "best": "O(1)",
        "avg": "O(1)",
        "worst": "O(1)",
        "space": "O(1) Auxiliary",
        "stable": "Yes",
        "inplace": "Yes",
        "recursive": "No",
        "apps": "Direct value modifications, replacing outdated values.",
        "pros": "Instantaneous access and replacement.",
        "cons": "Requires knowing the exact index beforehand."
    },
    "Array Reverse": {
        "desc": "Reversing the order of elements in place using two pointers.",
        "best": "O(N)",
        "avg": "O(N)",
        "worst": "O(N)",
        "space": "O(1) Auxiliary",
        "stable": "Yes",
        "inplace": "Yes",
        "recursive": "No",
        "apps": "Inverting lists, backtracking algorithms.",
        "pros": "Efficient and space-optimized.",
        "cons": "Alters the original database/array layout."
    }
}

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Load UI
        loader = QUiLoader()
        ui_file = QFile("main_window.ui")
        if not ui_file.open(QFile.ReadOnly):
            print("Failed to open main_window.ui")
            sys.exit(1)
        self.ui = loader.load(ui_file, self)
        ui_file.close()
        
        # Setup Stacked Widget
        self.stacked_widget = QStackedWidget(self)
        self.setCentralWidget(self.stacked_widget)
        
        # Instantiate and add Landing Page
        self.landing_page = LandingPageWidget(self)
        self.stacked_widget.addWidget(self.landing_page) # index 0
        self.stacked_widget.addWidget(self.ui.centralwidget) # index 1
        
        # Connect Landing Page signals
        self.landing_page.sorting_selected.connect(self.go_to_sorting)
        self.landing_page.array_selected.connect(self.go_to_array)
        
        # Inject Back to Home button in control panel of Sorting UI
        self.btn_home = QPushButton("← Home")
        self.btn_home.setObjectName("btn_home")
        self.ui.horizontalLayout_controls.insertWidget(0, self.btn_home)
        self.btn_home.clicked.connect(self.go_to_home)
        
        self.setWindowTitle("Algorithm Sorting Visualizer")
        self.resize(1200, 750)
        
        # Inject custom canvas and media controls inside the visualizer frame
        self.canvas = VisualizerWidget()
        layout = QVBoxLayout(self.ui.visualizer_frame)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        layout.addWidget(self.canvas)
        
        # Create Media Controls Panel at the bottom of the visualizer frame
        self.media_panel = QFrame(self.ui.visualizer_frame)
        self.media_panel.setObjectName("media_panel")
        self.media_panel.setFixedHeight(45)
        
        self.media_layout = QHBoxLayout(self.media_panel)
        self.media_layout.setContentsMargins(15, 0, 15, 0)
        self.media_layout.setSpacing(10)
        
        self.btn_reset = QPushButton("⏮")
        self.btn_reset.setObjectName("btn_media")
        self.btn_reset.setToolTip("Reset to start")
        
        self.btn_prev = QPushButton("⏪")
        self.btn_prev.setObjectName("btn_media")
        self.btn_prev.setToolTip("Step backward")
        
        self.btn_play = QPushButton("▶")
        self.btn_play.setObjectName("btn_media_play")
        self.btn_play.setToolTip("Play / Pause")
        
        self.btn_next = QPushButton("⏩")
        self.btn_next.setObjectName("btn_media")
        self.btn_next.setToolTip("Step forward")
        
        self.btn_skip = QPushButton("⏭")
        self.btn_skip.setObjectName("btn_media")
        self.btn_skip.setToolTip("Skip to end")
        
        self.slider_progress = QSlider(Qt.Horizontal, self.media_panel)
        self.slider_progress.setObjectName("slider_progress")
        self.slider_progress.setEnabled(False)
        
        self.media_layout.addWidget(self.btn_reset)
        self.media_layout.addWidget(self.btn_prev)
        self.media_layout.addWidget(self.btn_play)
        self.media_layout.addWidget(self.btn_next)
        self.media_layout.addWidget(self.btn_skip)
        self.media_layout.addWidget(self.slider_progress)
        
        layout.addWidget(self.media_panel)
        
        # Playback system internal state
        self.playback_frames = []
        self.current_frame_idx = -1
        self.is_playing = False
        
        self.playback_timer = QTimer(self)
        self.playback_timer.timeout.connect(self.play_next_frame)
        
        # Connect media controls signals
        self.btn_reset.clicked.connect(self.reset_playback)
        self.btn_prev.clicked.connect(self.step_prev)
        self.btn_play.clicked.connect(self.toggle_play_pause)
        self.btn_next.clicked.connect(self.step_next)
        self.btn_skip.clicked.connect(self.skip_to_end)
        self.slider_progress.valueChanged.connect(self.on_slider_seek)
        
        # Define styles for toggle button states
        self.style_expanded = """
            QPushButton#btn_sidebar_toggle {
                background-color: #e74c3c;
                color: #ffffff;
                border: 1px solid #c0392b;
                border-radius: 4px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton#btn_sidebar_toggle:hover {
                background-color: #c0392b;
            }
        """
        self.style_collapsed = """
            QPushButton#btn_sidebar_toggle {
                background-color: #2ecc71;
                color: #ffffff;
                border: 1px solid #27ae60;
                border-radius: 4px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton#btn_sidebar_toggle:hover {
                background-color: #27ae60;
            }
        """

        # Setup sidebar toggle container (to center the toggle button vertically)
        self.toggle_container = QWidget()
        self.toggle_container.setObjectName("toggle_container")
        self.toggle_container.setFixedWidth(16)
        
        toggle_layout = QVBoxLayout(self.toggle_container)
        toggle_layout.setContentsMargins(0, 0, 0, 0)
        toggle_layout.setSpacing(0)
        
        toggle_layout.addStretch()
        
        self.btn_sidebar_toggle = QPushButton("›")
        self.btn_sidebar_toggle.setObjectName("btn_sidebar_toggle")
        self.btn_sidebar_toggle.setFixedWidth(16)
        self.btn_sidebar_toggle.setFixedHeight(180) # Long handle matching red design
        self.btn_sidebar_toggle.setStyleSheet(self.style_expanded)
        toggle_layout.addWidget(self.btn_sidebar_toggle)
        
        toggle_layout.addStretch()
        
        self.ui.horizontalLayout_body.setSpacing(0)
        self.ui.horizontalLayout_body.insertWidget(1, self.toggle_container)
        self.btn_sidebar_toggle.clicked.connect(self.toggle_sidebar)
        
        # Setup sidebar animation
        self.sidebar_animation = QPropertyAnimation(self.ui.code_trace_panel, b"maximumWidth")
        self.sidebar_animation.setDuration(250)
        self.sidebar_animation.setEasingCurve(QEasingCurve.InOutQuad)
        
        # Add items to combo box
        self.ui.combo_algorithm.addItems([
            "Bubble Sort",
            "Selection Sort",
            "Insertion Sort",
            "Merge Sort",
            "Quick Sort",
            "Heap Sort",
            "Array Traversal",
            "Array Insert",
            "Array Delete",
            "Array Search",
            "Array Update",
            "Array Reverse"
        ])
        
        # Add items to language selector
        self.ui.combo_lang.addItems([
            "Pseudocode",
            "C++",
            "Python",
            "Java",
            "JavaScript"
        ])
        
        # Rebuild statistics dashboard cards dynamically
        self.rebuild_stats_panel()
        
        # Dynamically inject Distribution selector between Size and Speed
        self.ui.lbl_distribution = QLabel("Distribution")
        self.ui.lbl_distribution.setObjectName("lbl_dist")
        
        self.ui.combo_distribution = QComboBox()
        self.ui.combo_distribution.setObjectName("combo_distribution")
        self.ui.combo_distribution.setMinimumSize(120, 30)
        self.ui.combo_distribution.addItems([
            "Random",
            "Nearly Sorted",
            "Reverse Sorted",
            "Few Unique",
            "Many Duplicates",
            "Mountain",
            "Wave"
        ])
        self.ui.combo_distribution.currentTextChanged.connect(self.generate_new_array)
        
        self.vLayoutDist = QVBoxLayout()
        self.vLayoutDist.setSpacing(4)
        self.vLayoutDist.addWidget(self.ui.lbl_distribution)
        self.vLayoutDist.addWidget(self.ui.combo_distribution)
        self.ui.horizontalLayout_controls.insertLayout(3, self.vLayoutDist)
        
        # Reconstruct right sidebar as QTabWidget (Trace vs Details/Complexity Info)
        self.rebuild_right_sidebar()
        
        # Internal state
        self.array = []
        self.worker = None
        self.start_time = 0.0
        self.elapsed_accumulator = 0.0
        self.current_trace_line = -1
        
        # QTimer for elapsed time
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_elapsed_time)
        
        # Connect Controls
        self.ui.btn_generate.clicked.connect(self.generate_new_array)
        self.ui.btn_insert.clicked.connect(self.insert_custom_array)
        self.ui.btn_start.clicked.connect(self.start_sorting)
        self.ui.btn_pause.clicked.connect(self.toggle_pause)
        self.ui.btn_stop.clicked.connect(self.stop_sorting)
        
        # Dynamically change delay when slider moves
        self.ui.slider_speed.valueChanged.connect(self.update_live_speed)
        # Generate new array if spin box changes (only when idle)
        self.ui.spin_size.valueChanged.connect(self.generate_new_array)
        
        # Update code trace display when combo box changes
        self.ui.combo_algorithm.currentTextChanged.connect(self.load_trace_code)
        self.ui.combo_algorithm.currentTextChanged.connect(self.update_mode_ui)
        self.ui.combo_lang.currentTextChanged.connect(self.load_trace_code)
        
        # Apply Stylesheet
        self.apply_theme()

        # Load initial pseudocode
        self.load_trace_code()

        # Apply correct mode UI
        self.update_mode_ui()

        # Generate initial array
        self.generate_new_array()

    def rebuild_stats_panel(self):
        layout = self.ui.horizontalLayout_stats

        # Clear existing layout
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        self.stats_cards = {}

        algo = self.ui.combo_algorithm.currentText() if hasattr(self.ui, "combo_algorithm") else ""
        is_array_mode = algo.startswith("Array ")

        if is_array_mode:
            card_metrics = [
                ("Operations", "0", "card_operations"),
                ("Last Index", "-", "card_last_index"),
                ("Mode", "Array", "card_mode"),
                ("Array Size", "50", "card_size_val"),
                ("Speed", "50 ms", "card_speed")
            ]
            visible_metrics = {"Operations", "Last Index", "Mode"}
        else:
            card_metrics = [
                ("Comparisons", "0", "card_comparisons"),
                ("Swaps", "0", "card_swaps"),
                ("Elapsed Time", "0.0s", "card_time"),
                ("Current Pass", "-", "card_pass"),
                ("Current Step", "-", "card_step"),
                ("Array Size", "50", "card_size_val"),
                ("Speed", "50 ms", "card_speed")
            ]
            visible_metrics = {"Comparisons", "Swaps", "Current Pass"}

        for label, default_val, obj_name in card_metrics:
            card = QFrame(self.ui.stats_panel)
            card.setObjectName("dashboard_card")
            card.setFrameShape(QFrame.StyledPanel)

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(10, 8, 10, 8)
            card_layout.setSpacing(4)

            title_lbl = QLabel(label, card)
            title_lbl.setObjectName("card_title")
            title_lbl.setAlignment(Qt.AlignCenter)

            val_lbl = QLabel(default_val, card)
            val_lbl.setObjectName("card_value")
            val_lbl.setAlignment(Qt.AlignCenter)

            card_layout.addWidget(title_lbl)
            card_layout.addWidget(val_lbl)

            if label in visible_metrics:
                layout.addWidget(card)
            else:
                card.hide()

            self.stats_cards[label] = val_lbl

        # Add stretch to push the toggle button to the far right
        layout.addStretch()

        # Add the Setup/Config Panel toggle button on the far right of the Stats Bar
        self.btn_control_toggle = QPushButton("▲ Hide Settings", self.ui.stats_panel)
        self.btn_control_toggle.setObjectName("btn_control_toggle")
        self.btn_control_toggle.setToolTip("Hide configuration bar")
        self.btn_control_toggle.clicked.connect(self.toggle_control_panel)
        layout.addWidget(self.btn_control_toggle)

        # Reassign references safely for sorting mode only
        if not is_array_mode:
            self.ui.lbl_comparisons = self.stats_cards["Comparisons"]
            self.ui.lbl_swaps = self.stats_cards["Swaps"]
            self.ui.lbl_time = self.stats_cards["Elapsed Time"]

    def toggle_control_panel(self):
        is_collapsed = self.ui.control_panel.maximumHeight() == 0
        if is_collapsed:
            self.expand_control_panel()
        else:
            self.collapse_control_panel()

    def collapse_control_panel(self):
        if self.ui.control_panel.maximumHeight() == 0:
            return
            
        if not hasattr(self, "control_animation"):
            self.control_animation = QPropertyAnimation(self.ui.control_panel, b"maximumHeight")
            self.control_animation.setDuration(250)
            self.control_animation.setEasingCurve(QEasingCurve.InOutQuad)
            self.control_animation.finished.connect(self.on_control_animation_finished)
            
        self.control_animation.setStartValue(self.ui.control_panel.height())
        self.control_animation.setEndValue(0)
        self.control_animation.start()
        self.btn_control_toggle.setText("▼ Show Settings")
        self.btn_control_toggle.setToolTip("Show configuration bar")

    def expand_control_panel(self):
        if self.ui.control_panel.maximumHeight() > 0:
            return
            
        if not hasattr(self, "control_animation"):
            self.control_animation = QPropertyAnimation(self.ui.control_panel, b"maximumHeight")
            self.control_animation.setDuration(250)
            self.control_animation.setEasingCurve(QEasingCurve.InOutQuad)
            self.control_animation.finished.connect(self.on_control_animation_finished)
            
        end_height = self.ui.control_panel.sizeHint().height()
        if end_height < 50:
            end_height = 110
            
        self.control_animation.setStartValue(0)
        self.control_animation.setEndValue(end_height)
        self.control_animation.start()
        self.btn_control_toggle.setText("▲ Hide Settings")
        self.btn_control_toggle.setToolTip("Hide configuration bar")

    def on_control_animation_finished(self):
        if self.ui.control_panel.maximumHeight() > 0:
            self.ui.control_panel.setMaximumHeight(16777215)


    def rebuild_right_sidebar(self):
        self.right_tab = QTabWidget(self.ui.code_trace_panel)
        self.right_tab.setObjectName("right_tab")
        
        # 1. Trace Tab
        self.trace_tab = QWidget()
        self.trace_layout = QVBoxLayout(self.trace_tab)
        self.trace_layout.setContentsMargins(5, 5, 5, 5)
        self.trace_layout.setSpacing(10)
        
        # Re-parent language selection widgets to avoid layout ownership conflicts
        self.new_lang_layout = QHBoxLayout()
        self.new_lang_layout.setSpacing(6)
        self.new_lang_layout.addWidget(self.ui.lbl_lang)
        self.new_lang_layout.addWidget(self.ui.combo_lang)
        self.trace_layout.addLayout(self.new_lang_layout)
        
        # Trace Variables metadata panel
        self.variables_panel = QFrame(self.trace_tab)
        self.variables_panel.setObjectName("variables_panel")
        self.variables_layout = QHBoxLayout(self.variables_panel)
        self.variables_layout.setContentsMargins(10, 6, 10, 6)
        self.variables_layout.setSpacing(10)
        
        self.lbl_var_i = QLabel("i: -", self.variables_panel)
        self.lbl_var_i.setObjectName("metadata_lbl")
        self.lbl_var_i.setAlignment(Qt.AlignCenter)
        
        self.lbl_var_j = QLabel("j: -", self.variables_panel)
        self.lbl_var_j.setObjectName("metadata_lbl")
        self.lbl_var_j.setAlignment(Qt.AlignCenter)
        
        self.lbl_var_pass = QLabel("Pass: -", self.variables_panel)
        self.lbl_var_pass.setObjectName("metadata_lbl")
        self.lbl_var_pass.setAlignment(Qt.AlignCenter)
        
        self.lbl_var_depth = QLabel("Depth: -", self.variables_panel)
        self.lbl_var_depth.setObjectName("metadata_lbl")
        self.lbl_var_depth.setAlignment(Qt.AlignCenter)
        
        self.variables_layout.addWidget(self.lbl_var_i)
        self.variables_layout.addWidget(self.lbl_var_j)
        self.variables_layout.addWidget(self.lbl_var_pass)
        self.variables_layout.addWidget(self.lbl_var_depth)
        
        self.trace_layout.addWidget(self.variables_panel)
        
        # Re-parent explanation box, code lines list, and legend panel to trace tab
        self.trace_layout.addWidget(self.ui.lbl_step_desc)
        self.trace_layout.addWidget(self.ui.list_code_lines)
        self.trace_layout.addWidget(self.ui.legend_panel)
        
        # 2. Complexity & Info Tab
        self.info_tab = QWidget()
        self.info_scroll = QScrollArea(self.info_tab)
        self.info_scroll.setWidgetResizable(True)
        self.info_scroll.setObjectName("info_scroll")
        
        self.info_scroll_widget = QWidget()
        self.info_scroll_widget.setObjectName("info_scroll_widget")
        self.info_layout = QVBoxLayout(self.info_scroll_widget)
        self.info_layout.setContentsMargins(12, 12, 12, 12)
        self.info_layout.setSpacing(12)
        
        self.lbl_info_title = QLabel("Algorithm Details", self.info_scroll_widget)
        self.lbl_info_title.setObjectName("info_title")
        self.info_layout.addWidget(self.lbl_info_title)
        
        self.txt_info_desc = QLabel(self.info_scroll_widget)
        self.txt_info_desc.setWordWrap(True)
        self.txt_info_desc.setObjectName("info_desc")
        self.info_layout.addWidget(self.txt_info_desc)
        
        # Complexity Grid
        self.comp_frame = QFrame(self.info_scroll_widget)
        self.comp_frame.setObjectName("comp_frame")
        self.comp_grid = QGridLayout(self.comp_frame)
        self.comp_grid.setContentsMargins(10, 10, 10, 10)
        self.comp_grid.setSpacing(8)
        
        self.comp_grid.addWidget(QLabel("Best Case:", self.comp_frame), 0, 0)
        self.lbl_comp_best = QLabel("-", self.comp_frame)
        self.lbl_comp_best.setObjectName("val_best")
        self.comp_grid.addWidget(self.lbl_comp_best, 0, 1)
        
        self.comp_grid.addWidget(QLabel("Average Case:", self.comp_frame), 1, 0)
        self.lbl_comp_avg = QLabel("-", self.comp_frame)
        self.lbl_comp_avg.setObjectName("val_avg")
        self.comp_grid.addWidget(self.lbl_comp_avg, 1, 1)
        
        self.comp_grid.addWidget(QLabel("Worst Case:", self.comp_frame), 2, 0)
        self.lbl_comp_worst = QLabel("-", self.comp_frame)
        self.lbl_comp_worst.setObjectName("val_worst")
        self.comp_grid.addWidget(self.lbl_comp_worst, 2, 1)
        
        self.comp_grid.addWidget(QLabel("Space Complexity:", self.comp_frame), 3, 0)
        self.lbl_comp_space = QLabel("-", self.comp_frame)
        self.lbl_comp_space.setObjectName("val_space")
        self.comp_grid.addWidget(self.lbl_comp_space, 3, 1)
        
        self.info_layout.addWidget(self.comp_frame)
        
        # Attributes Horizontal panel
        self.attr_frame = QFrame(self.info_scroll_widget)
        self.attr_frame.setObjectName("attr_frame")
        self.attr_layout = QHBoxLayout(self.attr_frame)
        self.attr_layout.setContentsMargins(8, 8, 8, 8)
        self.attr_layout.setSpacing(10)
        
        self.lbl_attr_stable = QLabel("Stable: -", self.attr_frame)
        self.lbl_attr_stable.setObjectName("attr_lbl")
        self.lbl_attr_stable.setAlignment(Qt.AlignCenter)
        
        self.lbl_attr_inplace = QLabel("In-place: -", self.attr_frame)
        self.lbl_attr_inplace.setObjectName("attr_lbl")
        self.lbl_attr_inplace.setAlignment(Qt.AlignCenter)
        
        self.lbl_attr_recursive = QLabel("Recursive: -", self.attr_frame)
        self.lbl_attr_recursive.setObjectName("attr_lbl")
        self.lbl_attr_recursive.setAlignment(Qt.AlignCenter)
        
        self.attr_layout.addWidget(self.lbl_attr_stable)
        self.attr_layout.addWidget(self.lbl_attr_inplace)
        self.attr_layout.addWidget(self.lbl_attr_recursive)
        
        self.info_layout.addWidget(self.attr_frame)
        
        # Detail sections (Applications, Pros, Cons)
        self.lbl_apps_title = QLabel("Applications", self.info_scroll_widget)
        self.lbl_apps_title.setObjectName("section_title")
        self.info_layout.addWidget(self.lbl_apps_title)
        
        self.txt_apps = QLabel(self.info_scroll_widget)
        self.txt_apps.setWordWrap(True)
        self.txt_apps.setObjectName("section_body")
        self.info_layout.addWidget(self.txt_apps)
        
        self.lbl_pros_title = QLabel("Advantages", self.info_scroll_widget)
        self.lbl_pros_title.setObjectName("section_title")
        self.info_layout.addWidget(self.lbl_pros_title)
        
        self.txt_pros = QLabel(self.info_scroll_widget)
        self.txt_pros.setWordWrap(True)
        self.txt_pros.setObjectName("section_body")
        self.info_layout.addWidget(self.txt_pros)
        
        self.lbl_cons_title = QLabel("Disadvantages", self.info_scroll_widget)
        self.lbl_cons_title.setObjectName("section_title")
        self.info_layout.addWidget(self.lbl_cons_title)
        
        self.txt_cons = QLabel(self.info_scroll_widget)
        self.txt_cons.setWordWrap(True)
        self.txt_cons.setObjectName("section_body")
        self.info_layout.addWidget(self.txt_cons)
        
        self.info_layout.addStretch()
        self.info_scroll.setWidget(self.info_scroll_widget)
        
        info_tab_layout = QVBoxLayout(self.info_tab)
        info_tab_layout.setContentsMargins(0, 0, 0, 0)
        info_tab_layout.addWidget(self.info_scroll)
        
        # Add tabs
        self.right_tab.addTab(self.trace_tab, "Trace & Code")
        self.right_tab.addTab(self.info_tab, "Complexity & Info")
        
        # Clear original layout and insert Tab widget
        while self.ui.verticalLayout_trace.count():
            self.ui.verticalLayout_trace.takeAt(0)
            
        self.ui.verticalLayout_trace.addWidget(self.right_tab)

    def update_algorithm_info(self, algo):
        if algo not in ALGORITHMS_INFO:
            return
        info = ALGORITHMS_INFO[algo]
        self.lbl_info_title.setText(algo)
        self.txt_info_desc.setText(info["desc"])
        self.lbl_comp_best.setText(info["best"])
        self.lbl_comp_avg.setText(info["avg"])
        self.lbl_comp_worst.setText(info["worst"])
        self.lbl_comp_space.setText(info["space"])
        self.lbl_attr_stable.setText(f"Stable: {info['stable']}")
        self.lbl_attr_inplace.setText(f"In-place: {info['inplace']}")
        self.lbl_attr_recursive.setText(f"Recursive: {info['recursive']}")
        self.txt_apps.setText(info["apps"])
        self.txt_pros.setText(info["pros"])
        self.txt_cons.setText(info["cons"])

    def apply_theme(self):
        qss = """
        /* ============================================
           MAIN APPLICATION BACKGROUND
           ============================================ */
        QMainWindow {
            background-color: #121212;
        }

        QWidget#centralwidget {
            background-color: #121212;
        }

        /* ============================================
           PANELS - Flat, Dark, Rounded
           ============================================ */
        QFrame#control_panel {
            background-color: #1E1E1E;
            border-radius: 8px;
            border: 1px solid #333333;
        }

        QFrame#stats_panel {
            background-color: #1E1E1E;
            border-radius: 8px;
            border: 1px solid #333333;
        }

        QFrame#visualizer_frame {
            background-color: transparent;
            border: none;
        }

        QFrame#code_trace_panel {
            background-color: #1E1E1E;
            border-radius: 8px;
            border: 1px solid #333333;
        }

        /* ============================================
           COLOR LEGEND - Subtle, Modern Chips
           ============================================ */
        QFrame#legend_panel {
            background-color: transparent;
            border: none;
        }

        QLabel#legend_default, QLabel#legend_compare, QLabel#legend_swap, QLabel#legend_pivot, QLabel#legend_sorted {
            font-size: 10px;
            font-weight: 600;
            border-radius: 4px;
            padding: 4px 8px;
            color: #ffffff;
        }

        QLabel#legend_default {
            background-color: #a2d5f2;
            color: #2c3e50;
        }

        QLabel#legend_compare {
            background-color: #f39c12;
            color: #ffffff;
        }

        QLabel#legend_swap {
            background-color: #e74c3c;
            color: #ffffff;
        }

        QLabel#legend_pivot {
            background-color: #9b59b6;
            color: #ffffff;
        }

        QLabel#legend_sorted {
            background-color: #2ecc71;
            color: #ffffff;
        }

        /* ============================================
           TYPOGRAPHY - Clean Sans-Serif
           ============================================ */
        QLabel {
            color: #a0a0a5;
            font-family: "Segoe UI", "Roboto", "Helvetica Neue", sans-serif;
            font-size: 12px;
            font-weight: 500;
        }

        QLabel#lbl_comparisons, QLabel#lbl_swaps, QLabel#lbl_time {
            color: #e0e0e0;
            font-size: 13px;
            font-weight: 600;
        }

        /* Step explanation banner */
        QLabel#lbl_step_desc {
            background-color: #e67e22;
            color: #ffffff;
            font-family: "Segoe UI", "Roboto", sans-serif;
            font-weight: 600;
            font-size: 13px;
            border-radius: 6px;
            padding: 10px;
            border: none;
        }

        /* ============================================
           CODE TRACE - Monospace, Dark Editor
           ============================================ */
        QListWidget#list_code_lines {
            background-color: #1E1E1E;
            border: 1px solid #333333;
            border-radius: 6px;
            color: #d4d4d4;
            font-family: "Consolas", "Fira Code", "Courier New", monospace;
            font-size: 12px;
            padding: 4px;
        }

        QListWidget#list_code_lines::item {
            padding: 6px 8px;
            border-radius: 3px;
            background-color: transparent;
            color: #d4d4d4;
        }

        /* Active line selection */
        QListWidget#list_code_lines::item:selected {
            background-color: #007ACC;
            color: #ffffff;
            font-weight: bold;
        }

        QListWidget#list_code_lines::item:hover {
            background-color: #2A2D2E;
        }

        /* ============================================
           INPUTS - Flat, Subtle Borders
           ============================================ */
        QComboBox {
            background-color: #252526;
            color: #e0e0e0;
            border: 1px solid #3E3E42;
            border-radius: 4px;
            padding: 6px 10px;
            font-family: "Segoe UI", "Roboto", sans-serif;
            font-size: 13px;
            min-height: 20px;
        }

        QComboBox:hover {
            border: 1px solid #007ACC;
        }

        QComboBox::drop-down {
            border: none;
            width: 20px;
        }

        QComboBox::down-arrow {
            image: none;
            border-left: 5px solid transparent;
            border-right: 5px solid transparent;
            border-top: 5px solid #a0a0a5;
            margin-right: 5px;
        }

        QComboBox QAbstractItemView {
            background-color: #252526;
            color: #e0e0e0;
            selection-background-color: #007ACC;
            border: 1px solid #3E3E42;
            border-radius: 4px;
            padding: 4px;
        }

        QSpinBox {
            background-color: #252526;
            color: #e0e0e0;
            border: 1px solid #3E3E42;
            border-radius: 4px;
            padding: 6px;
            font-family: "Segoe UI", "Roboto", sans-serif;
            font-size: 13px;
            min-height: 20px;
        }

        QSpinBox:hover {
            border: 1px solid #007ACC;
        }

        QSpinBox::up-button, QSpinBox::down-button {
            border: none;
            background: transparent;
            width: 16px;
        }

        QSpinBox::up-arrow, QSpinBox::down-arrow {
            width: 8px;
            height: 8px;
        }

        QLineEdit {
            background-color: #252526;
            color: #e0e0e0;
            border: 1px solid #3E3E42;
            border-radius: 4px;
            padding: 6px 10px;
            font-family: "Segoe UI", "Roboto", sans-serif;
            font-size: 13px;
        }

        QLineEdit:hover {
            border: 1px solid #007ACC;
        }

        QLineEdit:focus {
            border: 1px solid #007ACC;
            background-color: #2A2D2E;
        }

        /* ============================================
           BUTTONS - Flat, Rounded, Interactive
           ============================================ */
        QPushButton {
            background-color: #2D2D30;
            color: #e0e0e0;
            border: 1px solid #3E3E42;
            border-radius: 4px;
            padding: 8px 16px;
            font-family: "Segoe UI", "Roboto", sans-serif;
            font-weight: 600;
            font-size: 13px;
            min-height: 20px;
        }

        QPushButton:hover {
            background-color: #3E3E42;
            border: 1px solid #007ACC;
        }

        QPushButton:pressed {
            background-color: #007ACC;
            color: #FFFFFF;
            border: 1px solid #007ACC;
        }

        QPushButton:disabled {
            background-color: #1E1E1E;
            color: #5A5A60;
            border-color: #2D2D30;
        }

        /* Primary Action: Start */
        QPushButton#btn_start {
            background-color: #2ecc71;
            color: #ffffff;
            border: none;
        }

        QPushButton#btn_start:hover {
            background-color: #27ae60;
        }

        QPushButton#btn_start:pressed {
            background-color: #1e8449;
        }

        QPushButton#btn_start:disabled {
            background-color: #1e4d30;
            color: #88cfa5;
        }

        /* Danger Action: Stop */
        QPushButton#btn_stop {
            background-color: #e74c3c;
            color: #ffffff;
            border: none;
        }

        QPushButton#btn_stop:hover {
            background-color: #c0392b;
        }

        QPushButton#btn_stop:pressed {
            background-color: #962d22;
        }

        QPushButton#btn_stop:disabled {
            background-color: #5c2c27;
            color: #d99a93;
        }

        /* Warning Action: Pause */
        QPushButton#btn_pause {
            background-color: #f39c12;
            color: #ffffff;
            border: none;
        }

        QPushButton#btn_pause:hover {
            background-color: #d35400;
        }

        QPushButton#btn_pause:pressed {
            background-color: #a04000;
        }

        QPushButton#btn_pause:disabled {
            background-color: #63471c;
            color: #dfbe8f;
        }

        /* ============================================
           SLIDERS - Modern, Minimal
           ============================================ */
        QSlider::groove:horizontal {
            border: 1px solid #3E3E42;
            height: 6px;
            background: #252526;
            border-radius: 3px;
        }

        QSlider::handle:horizontal {
            background: #007ACC;
            border: none;
            width: 14px;
            height: 14px;
            margin: -4px 0;
            border-radius: 7px;
        }

        QSlider::handle:horizontal:hover {
            background: #0098ff;
        }

        QSlider::handle:horizontal:pressed {
            background: #005a9e;
        }

        /* ============================================
           SCROLLBARS - Thin, Dark
           ============================================ */
        QScrollBar:vertical {
            border: none;
            background: #1E1E1E;
            width: 10px;
            margin: 0px 0px 0px 0px;
        }

        QScrollBar::handle:vertical {
            background: #3E3E42;
            border-radius: 5px;
            min-height: 20px;
        }

        QScrollBar::handle:vertical:hover {
            background: #007ACC;
        }

        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
            border: none;
            background: none;
            height: 0px;
        }

        QScrollBar:horizontal {
            border: none;
            background: #1E1E1E;
            height: 10px;
            margin: 0px 0px 0px 0px;
        }

        QScrollBar::handle:horizontal {
            background: #3E3E42;
            border-radius: 5px;
            min-width: 20px;
        }

        QScrollBar::handle:horizontal:hover {
            background: #007ACC;
        }

        QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
            border: none;
            background: none;
            width: 0px;
        }

        /* Back to Home Button */
        QPushButton#btn_home {
            background-color: #1A1A1E;
            color: #7fffd4;
            border: 1px solid #333333;
        }
        QPushButton#btn_home:hover {
            background-color: #25252b;
            border: 1px solid #7fffd4;
        }

        /* Sidebar Toggle Button */
        QPushButton#btn_sidebar_toggle {
            background-color: #1A1A1E;
            color: #7fffd4;
            border: 1px solid #333333;
            border-radius: 4px;
            font-size: 16px;
            font-weight: bold;
            padding: 0px;
        }
        QPushButton#btn_sidebar_toggle:hover {
            background-color: #25252b;
            border: 1px solid #7fffd4;
        }

        /* Control Panel Toggle Button */
        QPushButton#btn_control_toggle {
            background-color: #1A1A1E;
            color: #7fffd4;
            border: 1px solid #333333;
            border-radius: 4px;
            font-size: 11px;
            font-weight: bold;
            padding: 4px 10px;
        }
        QPushButton#btn_control_toggle:hover {
            background-color: #25252b;
            border: 1px solid #7fffd4;
        }
        /* ============================================
           MEDIA CONTROLS PLAYER BAR
           ============================================ */
        QFrame#media_panel {
            background-color: #1E1E1E;
            border-radius: 8px;
            border: 1px solid #333333;
        }

        QPushButton#btn_media {
            background-color: #2D2D30;
            color: #e0e0e0;
            border: 1px solid #3E3E42;
            border-radius: 4px;
            padding: 4px 8px;
            font-size: 14px;
            min-height: 24px;
            min-width: 35px;
            max-width: 35px;
        }

        QPushButton#btn_media:hover {
            background-color: #3E3E42;
            border: 1px solid #007ACC;
        }

        QPushButton#btn_media_play {
            background-color: #2ecc71;
            color: #ffffff;
            border: none;
            border-radius: 4px;
            padding: 4px 10px;
            font-size: 14px;
            min-height: 24px;
            min-width: 35px;
            max-width: 35px;
        }

        QPushButton#btn_media_play:hover {
            background-color: #27ae60;
        }

        /* Seek Progress Slider styling matching VisuAlgo */
        QSlider::groove:horizontal#slider_progress {
            border: none;
            height: 6px;
            background: #3E3E42;
            border-radius: 3px;
        }

        QSlider::sub-page:horizontal#slider_progress {
            background: #ffd200; /* Neon yellow active track */
            border-radius: 3px;
        }

        QSlider::handle:horizontal#slider_progress {
            background: #ffffff; /* White circular seek knob */
            border: none;
            width: 12px;
            height: 12px;
            margin: -3px 0;
            border-radius: 6px;
        }

        QSlider::handle:horizontal#slider_progress:hover {
            background: #ffd200;
        }

        /* Dashboard Cards for statistics */
        QFrame#dashboard_card {
            background-color: #1E1E1E;
            border-radius: 6px;
            border: 1px solid #333333;
            min-width: 90px;
        }
        QFrame#dashboard_card:hover {
            border-color: #007ACC;
            background-color: #252526;
        }
        QLabel#card_title {
            color: #888888;
            font-size: 9px;
            font-weight: bold;
            text-transform: uppercase;
        }
        QLabel#card_value {
            color: #ffffff;
            font-size: 14px;
            font-weight: bold;
        }

        /* QTabWidget premium styling */
        QTabWidget::pane {
            border: 1px solid #333333;
            background-color: #1E1E1E;
            border-radius: 6px;
            top: -1px;
        }
        QTabBar::tab {
            background-color: #252526;
            color: #888888;
            border: 1px solid #333333;
            border-bottom-color: none;
            border-top-left-radius: 4px;
            border-top-right-radius: 4px;
            padding: 6px 12px;
            font-weight: bold;
            font-size: 11px;
        }
        QTabBar::tab:selected {
            background-color: #1E1E1E;
            color: #7fffd4;
            border-color: #333333;
            border-bottom-color: #1E1E1E;
        }
        QTabBar::tab:hover {
            background-color: #2D2D30;
            color: #ffffff;
        }

        /* Metadata trace variables */
        QFrame#variables_panel {
            background-color: #252526;
            border-radius: 4px;
            border: 1px solid #333333;
        }
        QLabel#metadata_lbl {
            color: #7fffd4;
            font-size: 11px;
            font-weight: bold;
            font-family: monospace;
        }

        /* Complexity Details scroll & layout */
        QScrollArea#info_scroll {
            border: none;
            background-color: transparent;
        }
        QWidget#info_scroll_widget {
            background-color: transparent;
        }
        QLabel#info_title {
            color: #7fffd4;
            font-size: 16px;
            font-weight: bold;
            padding-bottom: 4px;
        }
        QLabel#info_desc {
            color: #d4d4d4;
            font-size: 12px;
            line-height: 16px;
        }
        QFrame#comp_frame {
            background-color: #252526;
            border-radius: 6px;
            border: 1px solid #333333;
        }
        QFrame#comp_frame QLabel {
            color: #a0a0a5;
            font-size: 11px;
            font-weight: bold;
        }
        QFrame#comp_frame QLabel#val_best, QFrame#comp_frame QLabel#val_avg, QFrame#comp_frame QLabel#val_worst {
            color: #ff9f43;
            font-weight: bold;
            font-family: monospace;
        }
        QFrame#comp_frame QLabel#val_space {
            color: #2ec4b6;
            font-weight: bold;
            font-family: monospace;
        }
        QFrame#attr_frame {
            background-color: #252526;
            border-radius: 4px;
            border: 1px solid #333333;
        }
        QLabel#attr_lbl {
            color: #7fffd4;
            font-size: 11px;
            font-weight: bold;
        }
        QLabel#section_title {
            color: #ffffff;
            font-size: 13px;
            font-weight: bold;
            border-bottom: 1px solid #333333;
            padding-bottom: 2px;
            margin-top: 8px;
        }
        QLabel#section_body {
            color: #b2bec3;
            font-size: 11px;
            line-height: 14px;
        }
        """
        self.setStyleSheet(qss)

    def go_to_sorting(self):
        self.stacked_widget.setCurrentIndex(1)

        self.ui.combo_algorithm.blockSignals(True)
        self.ui.combo_algorithm.clear()
        self.ui.combo_algorithm.addItems([
            "Bubble Sort",
            "Selection Sort",
            "Insertion Sort",
            "Merge Sort",
            "Quick Sort",
            "Heap Sort"
        ])
        self.ui.combo_algorithm.blockSignals(False)

        self.ui.combo_algorithm.setCurrentText("Bubble Sort")
        self.update_mode_ui()
        self.load_trace_code()
        self.generate_new_array()

    def go_to_array(self):
        self.stacked_widget.setCurrentIndex(1)

        self.ui.combo_algorithm.blockSignals(True)
        self.ui.combo_algorithm.clear()
        self.ui.combo_algorithm.addItems([
            "Array Traversal",
            "Array Insert",
            "Array Delete",
            "Array Search",
            "Array Update",
            "Array Reverse"
        ])
        self.ui.combo_algorithm.blockSignals(False)

        self.ui.combo_algorithm.setCurrentText("Array Traversal")
        self.update_mode_ui()
        self.load_trace_code()
        self.generate_new_array()
        
    def go_to_home(self):
        self.stop_sorting()
        self.ui.control_panel.setMaximumHeight(16777215)
        self.stacked_widget.setCurrentIndex(0)

    def set_sidebar_widgets_visible(self, visible):
        self.right_tab.setVisible(visible)

    def toggle_sidebar(self):
        is_collapsed = self.ui.code_trace_panel.maximumWidth() == 0
        self.ui.code_trace_panel.setMinimumWidth(0)
        
        if is_collapsed:
            self.set_sidebar_widgets_visible(True)
            self.sidebar_animation.setStartValue(0)
            self.sidebar_animation.setEndValue(380)
            self.btn_sidebar_toggle.setText("›")
            self.btn_sidebar_toggle.setStyleSheet(self.style_expanded)
            self.sidebar_animation.start()
        else:
            self.set_sidebar_widgets_visible(False)
            self.sidebar_animation.setStartValue(self.ui.code_trace_panel.width())
            self.sidebar_animation.setEndValue(0)
            self.btn_sidebar_toggle.setText("‹")
            self.btn_sidebar_toggle.setStyleSheet(self.style_collapsed)
            self.sidebar_animation.start()

    def load_trace_code(self):
        algo = self.ui.combo_algorithm.currentText()
        lang = self.ui.combo_lang.currentText()
        
        # Reset playback state on algorithm/language selection change
        self.playback_timer.stop()
        self.timer.stop()
        self.is_playing = False
        self.playback_frames = []
        self.current_frame_idx = -1
        
        self.slider_progress.setEnabled(False)
        self.slider_progress.blockSignals(True)
        self.slider_progress.setValue(0)
        self.slider_progress.blockSignals(False)
        
        self.btn_play.setText("▶")
        self.btn_play.setStyleSheet("")
        
        # Synchronize algorithm name with canvas visualizer
        self.canvas.algorithm_name = algo
        self.canvas.update()
        
        # Update details/complexity tab
        self.update_algorithm_info(algo)
        
        self.ui.list_code_lines.clear()
        is_array_op = algo.startswith("Array ")
        if is_array_op:
            code_dict = {
                "Pseudocode": ARRAY_OPS_CODE,
                "C++": ARRAY_OPS_CPP_CODE,
                "Python": ARRAY_OPS_PY_CODE,
                "Java": ARRAY_OPS_JAVA_CODE,
                "JavaScript": ARRAY_OPS_JS_CODE
            }.get(lang, ARRAY_OPS_CODE)
        else:
            code_dict = {
                "Pseudocode": ALGORITHMS_CODE,
                "C++": ALGORITHMS_CPP_CODE,
                "Python": ALGORITHMS_PY_CODE,
                "Java": ALGORITHMS_JAVA_CODE,
                "JavaScript": ALGORITHMS_JS_CODE
            }.get(lang, ALGORITHMS_CODE)
        
        if algo in code_dict:
            for line in code_dict[algo]:
                self.ui.list_code_lines.addItem(line)
                
        # Re-apply active highlight if running
        if self.is_playing:
            if 0 <= self.current_trace_line < self.ui.list_code_lines.count():
                self.ui.list_code_lines.setCurrentRow(self.current_trace_line)
        else:
            self.ui.lbl_step_desc.setText("Select an algorithm and press Start to view execution details.")
            self.ui.list_code_lines.clearSelection()
            # Also update speed card value
            self.stats_cards["Speed"].setText(f"{self.ui.slider_speed.value()} ms")

    def generate_new_array(self):
        self.playback_timer.stop()
        self.timer.stop()
        self.is_playing = False
        self.playback_frames = []
        self.current_frame_idx = -1
        
        self.slider_progress.setEnabled(False)
        self.slider_progress.blockSignals(True)
        self.slider_progress.setValue(0)
        self.slider_progress.blockSignals(False)
        
        self.btn_play.setText("▶")
        self.btn_play.setStyleSheet("")
        
        # Reset top controls
        self.ui.btn_start.setEnabled(True)
        self.ui.btn_pause.setEnabled(False)
        self.ui.btn_stop.setEnabled(False)
        self.ui.btn_generate.setEnabled(True)
        self.ui.btn_insert.setEnabled(True)
        self.ui.line_custom_array.setEnabled(True)
        self.ui.line_operation_input.setEnabled(True)
        self.ui.spin_size.setEnabled(True)
        self.ui.combo_algorithm.setEnabled(True)
        
        size = self.ui.spin_size.value()
        dist = self.ui.combo_distribution.currentText()
        
        if dist == "Nearly Sorted":
            arr = sorted([random.randint(15, 480) for _ in range(size)])
            # Swap a few elements (e.g. 5-10% of array elements)
            swaps_count = max(1, int(size * 0.08))
            for _ in range(swaps_count):
                idx = random.randint(0, size - 2)
                arr[idx], arr[idx + 1] = arr[idx + 1], arr[idx]
        elif dist == "Reverse Sorted":
            arr = sorted([random.randint(15, 480) for _ in range(size)], reverse=True)
        elif dist == "Few Unique":
            uniques = [random.randint(50, 450) for _ in range(4)]
            arr = [random.choice(uniques) for _ in range(size)]
        elif dist == "Many Duplicates":
            uniques = [random.randint(50, 450) for _ in range(max(2, size // 5))]
            arr = [random.choice(uniques) for _ in range(size)]
        elif dist == "Mountain":
            half = size // 2
            left = sorted([random.randint(15, 480) for _ in range(half)])
            right = sorted([random.randint(15, 480) for _ in range(size - half)], reverse=True)
            arr = left + right
        elif dist == "Wave":
            import math
            arr = []
            for k in range(size):
                angle = (k / size) * 4 * math.pi # 2 full wave cycles
                val = int(240 + 200 * math.sin(angle) + random.randint(-15, 15))
                arr.append(max(15, min(480, val)))
        else: # Random
            arr = [random.randint(15, 480) for _ in range(size)]
            
        self.array = arr
        self.canvas.update_data(self.array, {})
        
        
        # Reset Stats & description
        self.ui.lbl_comparisons.setText("Comparisons: 0")
        self.ui.lbl_swaps.setText("Swaps: 0")
        self.ui.lbl_time.setText("Time: 0.0s")
        if self.ui.combo_algorithm.currentText().startswith("Array "):
            self.ui.lbl_step_desc.setText("Working array prepared. Choose an array operation and run it.")
        else:
            self.ui.lbl_step_desc.setText("Array generated. Click Start or Play to begin sorting.")
        self.ui.list_code_lines.clearSelection()
        self.current_trace_line = -1
        
        # Update dashboard stats
        self.stats_cards["Array Size"].setText(str(size))
        self.stats_cards["Speed"].setText(f"{self.ui.slider_speed.value()} ms")
        self.stats_cards["Comparisons"].setText("0")
        self.stats_cards["Swaps"].setText("0")
        self.stats_cards["Elapsed Time"].setText("0.0s")
        self.stats_cards["Current Pass"].setText("-")
        self.stats_cards["Current Step"].setText("-")
        
        # Reset trace variables
        self.lbl_var_i.setText("i: -")
        self.lbl_var_j.setText("j: -")
        self.lbl_var_pass.setText("Pass: -")
        self.lbl_var_depth.setText("Depth: -")
        
    def update_mode_ui(self):
        algo = self.ui.combo_algorithm.currentText()
        is_array_mode = algo.startswith("Array ")

        # ---------- Show / Hide mode-specific controls ----------
        self.ui.lbl_operation_input.setVisible(is_array_mode)
        self.ui.line_operation_input.setVisible(is_array_mode)

        # Insert / load array button visible in both modes
        self.ui.btn_insert.setVisible(True)

        # Sorting-only controls
        if hasattr(self.ui, "lbl_size"):
            self.ui.lbl_size.setVisible(not is_array_mode)
        self.ui.spin_size.setVisible(not is_array_mode)

        if hasattr(self.ui, "lbl_distribution"):
            self.ui.lbl_distribution.setVisible(not is_array_mode)
        if hasattr(self.ui, "combo_distribution"):
            self.ui.combo_distribution.setVisible(not is_array_mode)

        # ---------- Mode-specific text / labels ----------
        if is_array_mode:
            # Left control labels
            if hasattr(self.ui, "lbl_custom"):
                self.ui.lbl_custom.setText("Working Array")
            if hasattr(self.ui, "lbl_operation_input"):
                self.ui.lbl_operation_input.setText("Array Operation Console")

            # Input placeholders
            self.ui.line_custom_array.setPlaceholderText("e.g. 10, 25, 7, 90, 42")
            self.ui.line_operation_input.setPlaceholderText(
                "Traversal/Reverse: no input | Insert: index,value | Delete/Search: value/index | Update: index,newValue"
            )

            # Button text
            self.ui.btn_generate.setText("Reset Array")
            self.ui.btn_insert.setText("Load Working Array")
            self.ui.btn_start.setText("Run Array Operation")

            # Step description panel default text
            if hasattr(self.ui, "lbl_step_desc"):
                self.ui.lbl_step_desc.setText(
                    "Array Operations Lab: load a working array and perform traversal, insert, delete, search, update or reverse."
                )

            # Window title
            self.setWindowTitle("Array Operations Lab")

            # Array mode color theme
            self.setStyleSheet("""
                QWidget {
                    background-color: #1e1e2f;
                    color: #f5f5f5;
                    font-size: 11pt;
                }
                QFrame#control_panel, QFrame#stats_panel, QFrame#code_trace_panel, QFrame#legend_panel, QFrame#visualizer_frame {
                    background-color: #25253a;
                    border: 1px solid #3a3a5c;
                    border-radius: 10px;
                }
                QPushButton {
                    background-color: #8e44ad;
                    color: white;
                    border: none;
                    border-radius: 8px;
                    padding: 6px 12px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #9b59b6;
                }
                QComboBox, QLineEdit, QSpinBox, QListWidget {
                    background-color: #2f2f46;
                    color: white;
                    border: 1px solid #55557a;
                    border-radius: 6px;
                    padding: 4px;
                }
                QLabel {
                    color: #f5f5f5;
                }
            """)

        else:
            # Left control labels
            if hasattr(self.ui, "lbl_custom"):
                self.ui.lbl_custom.setText("Dataset Input (comma-separated)")
            if hasattr(self.ui, "lbl_operation_input"):
                self.ui.lbl_operation_input.setText("Operation Input")

            # Input placeholders
            self.ui.line_custom_array.setPlaceholderText("e.g. 50, 120, 30, 200, 100")
            self.ui.line_operation_input.setPlaceholderText("")

            # Button text
            self.ui.btn_generate.setText("Generate / Reset")
            self.ui.btn_insert.setText("Load Custom Array")
            self.ui.btn_start.setText("Run Visualizer")

            # Step description panel default text
            if hasattr(self.ui, "lbl_step_desc"):
                self.ui.lbl_step_desc.setText(
                    "Sorting Visualizer: generate an array and watch the selected sorting algorithm step by step."
                )

            # Window title
            self.setWindowTitle("Sorting Visualizer")

            # Sorting mode color theme
            self.setStyleSheet("""
                QWidget {
                    background-color: #1e1e2f;
                    color: #f5f5f5;
                    font-size: 11pt;
                }

                QFrame#control_panel, QFrame#stats_panel, QFrame#code_trace_panel, QFrame#legend_panel, QFrame#visualizer_frame {
                    background-color: #25253a;
                    border: 1px solid #3a3a5c;
                    border-radius: 10px;
                }

                QPushButton {
                    background-color: #8e44ad;
                    color: white;
                    border: none;
                    border-radius: 8px;
                    padding: 6px 12px;
                    font-weight: bold;
                }

                QPushButton:hover {
                    background-color: #9b59b6;
                }

                QComboBox, QLineEdit, QSpinBox, QListWidget {
                    background-color: #2f2f46;
                    color: white;
                    border: 1px solid #55557a;
                    border-radius: 6px;
                    padding: 4px;
                }

                QLabel {
                    color: #f5f5f5;
                }
            """)
            self.rebuild_stats_panel()

    def insert_custom_array(self):
        # Reset playback state
        self.playback_timer.stop()
        self.timer.stop()
        self.is_playing = False
        self.playback_frames = []
        self.current_frame_idx = -1
        
        self.slider_progress.setEnabled(False)
        self.slider_progress.blockSignals(True)
        self.slider_progress.setValue(0)
        self.slider_progress.blockSignals(False)
        
        self.btn_play.setText("▶")
        self.btn_play.setStyleSheet("")
        
        # Reset top controls
        self.ui.btn_start.setEnabled(True)
        self.ui.btn_pause.setEnabled(False)
        self.ui.btn_stop.setEnabled(False)
        self.ui.btn_generate.setEnabled(True)
        self.ui.btn_insert.setEnabled(True)
        self.ui.line_custom_array.setEnabled(True)
        self.ui.line_operation_input.setEnabled(True)
        self.ui.spin_size.setEnabled(True)
        self.ui.combo_algorithm.setEnabled(True)
        
        raw_text = self.ui.line_custom_array.text().strip()
        if not raw_text:
            QMessageBox.warning(self, "Invalid Input", "Please enter some numbers first.")
            return
            
        try:
            parsed_array = [int(x.strip()) for x in raw_text.split(',') if x.strip()]
            if not parsed_array:
                QMessageBox.warning(self, "Invalid Input", "Please enter a valid list of numbers.")
                return
            if len(parsed_array) < 5:
                QMessageBox.warning(self, "Invalid Input", "Please enter at least 5 numbers for visualization.")
                return
            if len(parsed_array) > 300:
                QMessageBox.warning(self, "Invalid Input", "Please limit custom arrays to 300 elements.")
                return
            for val in parsed_array:
                if val <= 0:
                    QMessageBox.warning(self, "Invalid Input", "All array elements must be positive integers.")
                    return
            
            # Temporarily block signals to avoid triggering automatic generation
            self.ui.spin_size.blockSignals(True)
            self.ui.spin_size.setValue(len(parsed_array))
            self.ui.spin_size.blockSignals(False)

            self.array = parsed_array
            self.canvas.update_data(self.array, {})
            
            
            # Reset Stats & description
            self.ui.lbl_comparisons.setText("Comparisons: 0")
            self.ui.lbl_swaps.setText("Swaps: 0")
            self.ui.lbl_time.setText("Time: 0.0s")
            if self.ui.combo_algorithm.currentText().startswith("Array "):
                self.ui.lbl_step_desc.setText("Working array loaded. Choose an array operation and run it.")
            else:
                self.ui.lbl_step_desc.setText("Custom array loaded. Click Start or Play to begin sorting.")
            self.ui.list_code_lines.clearSelection()
            self.current_trace_line = -1
            
            # Update dashboard stats
            self.stats_cards["Array Size"].setText(str(len(parsed_array)))
            self.stats_cards["Comparisons"].setText("0")
            self.stats_cards["Swaps"].setText("0")
            self.stats_cards["Elapsed Time"].setText("0.0s")
            self.stats_cards["Current Pass"].setText("-")
            self.stats_cards["Current Step"].setText("-")
            
            # Reset trace variables
            self.lbl_var_i.setText("i: -")
            self.lbl_var_j.setText("j: -")
            self.lbl_var_pass.setText("Pass: -")
            self.lbl_var_depth.setText("Depth: -")
            
        except ValueError:
            QMessageBox.warning(
                self, 
                "Parsing Error", 
                "Invalid format! Please enter only integers separated by commas (e.g. 50, 120, 30, 200, 100)."
            )

    def record_sorting(self):
        if not self.array:
            return
            
        algo = self.ui.combo_algorithm.currentText()
        is_array_op = algo.startswith("Array ")
        
        if is_array_op:
            param_str = self.ui.line_operation_input.text().strip()
            
            if algo == "Array Traversal" or algo == "Array Reverse":
                pass # No parameters needed
            elif algo == "Array Insert":
                try:
                    parts = param_str.split(",")
                    if len(parts) != 2:
                        raise ValueError()
                    idx = int(parts[0].strip())
                    val = int(parts[1].strip())
                    if idx < 0 or idx > len(self.array):
                        QMessageBox.warning(self, "Invalid Input", f"Index must be between 0 and {len(self.array)}.")
                        return
                except ValueError:
                    QMessageBox.warning(self, "Invalid Input", "Insert requires parameters in 'index,value' format (e.g., 2,99).")
                    return
            elif algo == "Array Delete":
                try:
                    if not param_str:
                        raise ValueError()
                    idx = int(param_str)
                    if idx < 0 or idx >= len(self.array):
                        QMessageBox.warning(self, "Invalid Input", f"Index must be between 0 and {len(self.array) - 1}.")
                        return
                except ValueError:
                    QMessageBox.warning(self, "Invalid Input", "Delete requires a valid index as an integer.")
                    return
            elif algo == "Array Search":
                try:
                    if not param_str:
                        raise ValueError()
                    val = int(param_str)
                except ValueError:
                    QMessageBox.warning(self, "Invalid Input", "Search requires a valid integer value.")
                    return
            elif algo == "Array Update":
                try:
                    parts = param_str.split(",")
                    if len(parts) != 2:
                        raise ValueError()
                    idx = int(parts[0].strip())
                    val = int(parts[1].strip())
                    if idx < 0 or idx >= len(self.array):
                        QMessageBox.warning(self, "Invalid Input", f"Index must be between 0 and {len(self.array) - 1}.")
                        return
                except ValueError:
                    QMessageBox.warning(self, "Invalid Input", "Update requires parameters in 'index,newValue' format (e.g., 1,250).")
                    return
            
            worker = ArrayWorker(self.array, algo, param_str, 0)
        else:
            worker = SortingWorker(self.array, algo, 0)
            
        worker.record_mode = True
        
        # Run synchronously in main thread to collect frames instantly
        worker.run()
        
        self.playback_frames = worker.recorded_frames

        if self.playback_frames:
            self.array = list(self.playback_frames[-1]["array"])
            self.slider_progress.setEnabled(True)
            self.slider_progress.blockSignals(True)
            self.slider_progress.setRange(0, len(self.playback_frames) - 1)
            self.slider_progress.setValue(0)
            self.slider_progress.blockSignals(False)
            self.current_frame_idx = 0
            self.show_frame(0)

    def show_frame(self, idx):
        if not self.playback_frames or idx < 0 or idx >= len(self.playback_frames):
            return
            
        self.current_frame_idx = idx
        frame = self.playback_frames[idx]
        
        # Update visualizer data (with callback if playing to coordinate animation pace)
        if self.is_playing:
            self.playback_timer.stop()
            self.canvas.update_data(frame["array"], frame["highlights"], self.on_frame_animation_finished)
        else:
            self.canvas.update_data(frame["array"], frame["highlights"])
            
        # Update slider position without triggering signals
        self.slider_progress.blockSignals(True)
        self.slider_progress.setValue(idx)
        self.slider_progress.blockSignals(False)
        
        # Update top stats and description
        self.ui.lbl_step_desc.setText(frame["description"])
        self.ui.lbl_comparisons.setText(f"Comparisons: {frame['comparisons']}")
        self.ui.lbl_swaps.setText(f"Swaps: {frame['swaps']}")
        
        # Update dashboard stats cards in real time
        self.stats_cards["Comparisons"].setText(str(frame["comparisons"]))
        self.stats_cards["Swaps"].setText(str(frame["swaps"]))
        self.stats_cards["Current Pass"].setText(str(frame.get("pass", "-")))
        self.stats_cards["Current Step"].setText(f"{idx} / {len(self.playback_frames)-1}")
        
        # Update educational variables trace panel
        self.lbl_var_i.setText(f"i: {frame.get('i', '-')}")
        self.lbl_var_j.setText(f"j: {frame.get('j', '-')}")
        self.lbl_var_pass.setText(f"Pass: {frame.get('pass', '-')}")
        self.lbl_var_depth.setText(f"Depth: {frame.get('depth', '-')}")
        
        # Update code trace active line
        self.current_trace_line = frame["line_num"]
        if 0 <= self.current_trace_line < self.ui.list_code_lines.count():
            self.ui.list_code_lines.setCurrentRow(self.current_trace_line)
        else:
            self.ui.list_code_lines.clearSelection()

    def on_frame_animation_finished(self):
        if self.is_playing:
            delay_ms = max(1, int(self.canvas.sorting_delay * 1000))
            self.playback_timer.start(delay_ms)

    def start_sorting(self):
        if not self.array:
            QMessageBox.warning(self, "No Array", "Please generate or load an array first.")
            return

    # If already playing, pause/resume through the media control logic
        if self.is_playing:
            self.toggle_play_pause()
            return

    # Always re-record frames for the currently selected algorithm/operation
            self.record_sorting()

        if not self.playback_frames:
            return

    # Lock controls while playback is active
        self.ui.combo_algorithm.setEnabled(False)
        self.ui.combo_lang.setEnabled(False)
        self.ui.spin_size.setEnabled(False)
        self.ui.slider_speed.setEnabled(False)
        self.ui.combo_distribution.setEnabled(False)
        self.ui.line_custom_array.setEnabled(False)
        self.ui.line_operation_input.setEnabled(False)
        self.ui.btn_generate.setEnabled(False)
        self.ui.btn_insert.setEnabled(False)
        self.ui.btn_start.setEnabled(False)
        self.ui.btn_pause.setEnabled(True)
        self.ui.btn_stop.setEnabled(True)

    # Reset playback state and start timer/playback
        self.current_frame_idx = 0
        self.elapsed_accumulator = 0.0
        self.start_time = time.time()
        self.timer.start(50)

        self.is_playing = True
        self.btn_play.setText("⏸")
        self.playback_timer.start(self.current_delay_ms())

    def toggle_play_pause(self):
        if not self.playback_frames:
            self.record_sorting()
            
        if not self.playback_frames:
            return
            
        self.is_playing = not self.is_playing
        
        if self.is_playing:
            # If we reached the end, reset to start first
            if self.current_frame_idx >= len(self.playback_frames) - 1:
                self.current_frame_idx = 0
                self.show_frame(0)
                
            self.btn_play.setText("⏸")
            self.btn_play.setStyleSheet("background-color: #ffd200; color: #000000;")
            
            # Start timer for playback
            delay_ms = max(1, 501 - self.ui.slider_speed.value())
            self.playback_timer.start(delay_ms)
            
            # Setup UI timer for elapsed time
            self.elapsed_accumulator = 0.0
            self.start_time = time.time()
            self.timer.start(100)
            
            # Lock inputs
            self.ui.btn_generate.setEnabled(False)
            self.ui.btn_insert.setEnabled(False)
            self.ui.line_custom_array.setEnabled(False)
            self.ui.line_operation_input.setEnabled(False)
            self.ui.spin_size.setEnabled(False)
            self.ui.combo_algorithm.setEnabled(False)
            
            self.ui.btn_start.setEnabled(False)
            self.ui.btn_pause.setEnabled(True)
            self.ui.btn_stop.setEnabled(True)
            
            self.ui.btn_pause.setText("Pause")
            self.ui.btn_pause.setStyleSheet("")
            
            # Collapse control panel
            self.collapse_control_panel()
        else:
            self.btn_play.setText("▶")
            self.btn_play.setStyleSheet("")
            
            self.playback_timer.stop()
            
            # Pause UI timer
            self.elapsed_accumulator += (time.time() - self.start_time)
            self.timer.stop()
            
            # Update top buttons
            self.ui.btn_start.setEnabled(True)
            self.ui.btn_pause.setEnabled(False)
            self.ui.btn_stop.setEnabled(True)

    def play_next_frame(self):
        if self.current_frame_idx < len(self.playback_frames) - 1:
            self.show_frame(self.current_frame_idx + 1)
        else:
            # Reached the end, pause
            self.is_playing = False
            self.btn_play.setText("▶")
            self.btn_play.setStyleSheet("")
            self.playback_timer.stop()
            self.timer.stop()
            
            # Show final elapsed time
            current_elapsed = self.elapsed_accumulator + (time.time() - self.start_time)
            self.ui.lbl_time.setText(f"Time: {current_elapsed:.1f}s")
            
            # Re-enable inputs
            self.ui.btn_generate.setEnabled(True)
            self.ui.btn_insert.setEnabled(True)
            self.ui.line_custom_array.setEnabled(True)
            self.ui.line_operation_input.setEnabled(True)
            self.ui.spin_size.setEnabled(True)
            self.ui.combo_algorithm.setEnabled(True)
            
            self.ui.btn_start.setEnabled(True)
            self.ui.btn_pause.setEnabled(False)
            self.ui.btn_stop.setEnabled(False)
            
            # Expand control panel
            self.expand_control_panel()

    def toggle_pause(self):
        self.toggle_play_pause()

    def stop_sorting(self):
        self.playback_timer.stop()
        self.timer.stop()
        self.is_playing = False
        self.btn_play.setText("▶")
        self.btn_play.setStyleSheet("")
        
        # Reset top controls
        self.ui.btn_start.setEnabled(True)
        self.ui.btn_pause.setEnabled(False)
        self.ui.btn_stop.setEnabled(False)
        self.ui.btn_generate.setEnabled(True)
        self.ui.btn_insert.setEnabled(True)
        self.ui.line_custom_array.setEnabled(True)
        self.ui.line_operation_input.setEnabled(True)
        self.ui.spin_size.setEnabled(True)
        self.ui.combo_algorithm.setEnabled(True)
        
        self.ui.lbl_time.setText("Time: 0.0s")
        self.elapsed_accumulator = 0.0
        
        if self.playback_frames:
            self.show_frame(0)
            
        # Expand control panel
        self.expand_control_panel()

    def step_prev(self):
        if self.is_playing:
            self.toggle_play_pause()
        if self.current_frame_idx > 0:
            self.show_frame(self.current_frame_idx - 1)

    def step_next(self):
        if self.is_playing:
            self.toggle_play_pause()
        if self.current_frame_idx < len(self.playback_frames) - 1:
            self.show_frame(self.current_frame_idx + 1)

    def reset_playback(self):
        if self.is_playing:
            self.toggle_play_pause()
        if self.playback_frames:
            self.show_frame(0)

    def skip_to_end(self):
        if self.is_playing:
            self.toggle_play_pause()
        if self.playback_frames:
            self.show_frame(len(self.playback_frames) - 1)

    def on_slider_seek(self, val):
        if self.is_playing:
            self.toggle_play_pause()
        self.show_frame(val)

    def update_live_speed(self):
        delay = (501 - self.ui.slider_speed.value()) / 1000.0
        self.canvas.sorting_delay = delay
        if self.is_playing and self.playback_timer.isActive():
            self.playback_timer.setInterval(max(1, int(delay * 1000.0)))
        # Update dashboard speed card
        self.stats_cards["Speed"].setText(f"{self.ui.slider_speed.value()} ms")

    def update_elapsed_time(self):
        current_elapsed = self.elapsed_accumulator + (time.time() - self.start_time)
        self.ui.lbl_time.setText(f"Time: {current_elapsed:.1f}s")
        # Update dashboard elapsed time card
        self.stats_cards["Elapsed Time"].setText(f"{current_elapsed:.1f}s")

    def closeEvent(self, event):
        self.playback_timer.stop()
        self.timer.stop()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
