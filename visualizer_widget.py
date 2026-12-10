import time
from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QColor, QFont, QPen, QPainterPath
from PySide6.QtCore import Qt, QRectF, QTimer

class VisualizerWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.array = []
        self.highlights = {}
        self.algorithm_name = "Bubble Sort"
        self.setMouseTracking(True)
        self.hovered_idx = -1
        
        # Swap Animation states
        self.anim_timer = QTimer(self)
        self.anim_timer.timeout.connect(self.animate_step)
        self.anim_progress = 1.0 # 1.0 means idle / no animation
        self.anim_indices = [] # Indices of elements currently swapping
        self.anim_start_time = 0.0
        self.sorting_delay = 0.15 # dynamic cap synced from UI
        self.on_animation_finished = None

    def mouseMoveEvent(self, event):
        pos = event.position()
        x_mouse = pos.x()
        
        n = len(self.array)
        if n == 0:
            self.hovered_idx = -1
            self.update()
            return
            
        canvas_width = self.width()
        max_bar_width = 35.0
        raw_bar_width = canvas_width / n if n > 0 else canvas_width
        
        if raw_bar_width > max_bar_width:
            bar_width = max_bar_width
            total_width = n * bar_width
            x_offset = (canvas_width - total_width) / 2.0
        else:
            bar_width = raw_bar_width
            x_offset = 0.0
            
        relative_x = x_mouse - x_offset
        if relative_x >= 0:
            idx = int(relative_x / bar_width)
            if 0 <= idx < n:
                if self.hovered_idx != idx:
                    self.hovered_idx = idx
                    self.update()
                return
                
        if self.hovered_idx != -1:
            self.hovered_idx = -1
            self.update()

    def leaveEvent(self, event):
        self.hovered_idx = -1
        self.update()

    def update_data(self, array, highlights=None, on_finished_callback=None):
        prev_array = list(self.array)
        self.array = list(array) if array else []
        self.highlights = highlights if highlights else {}
        self.on_animation_finished = on_finished_callback


        # SORTING MODE -> keep existing swap animation logic
        swap_indices = self.highlights.get("swap", [])
        has_aux = "aux_array" in self.highlights

        if not has_aux and len(swap_indices) == 2 and prev_array and len(prev_array) == len(self.array):
            i, j = swap_indices[0], swap_indices[1]

            if (
                0 <= i < len(self.array)
                and 0 <= j < len(self.array)
                and prev_array[i] == self.array[j]
                and prev_array[j] == self.array[i]
            ):
                self.anim_indices = [i, j]
                self.anim_progress = 0.0
                self.anim_start_time = time.time()

                fps_delay = 16  # ~60fps
                self.anim_timer.start(fps_delay)
                self.update()
                return

        # No animation case
        self.anim_indices = []
        self.anim_progress = 1.0
        self.anim_timer.stop()
        self.update()
        if self.on_animation_finished:
            self.on_animation_finished()

    def animate_step(self):
        elapsed = time.time() - self.anim_start_time
        duration = max(0.01, min(0.15, self.sorting_delay))
        
        self.anim_progress = elapsed / duration
        if self.anim_progress >= 1.0:
            self.anim_progress = 1.0
            self.anim_timer.stop()
            self.update()
            if self.on_animation_finished:
                self.on_animation_finished()
        else:
            self.update()

    def stop_animation(self):
        self.anim_timer.stop()
        self.anim_progress = 1.0
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        canvas_width = self.width()
        canvas_height = self.height()
        
        # Create rounded clipping path to restrict all rendering inside the clean card
        path = QPainterPath()
        path.addRoundedRect(QRectF(0.75, 0.75, canvas_width - 1.5, canvas_height - 1.5), 8, 8)
        painter.setClipPath(path)
        
        # 1. Fill dark canvas card background and border (matching professional dark theme)
        painter.setPen(QPen(QColor("#333333"), 1.5))
        painter.setBrush(QColor("#1E1E1E"))
        painter.drawRoundedRect(QRectF(0.75, 0.75, canvas_width - 1.5, canvas_height - 1.5), 8, 8)
        
        if not self.array:
            # Draw placeholder text when empty
            painter.setPen(QColor("#666666"))
            font = QFont("Segoe UI", 14, QFont.Weight.Bold)
            painter.setFont(font)
            painter.drawText(self.rect(), Qt.AlignCenter, "Generate or Insert an Array to Begin")
            return
        
        
        n = len(self.array)
        max_val = max(self.array) if self.array else 1
        
        # Limit bar width to prevent huge columns on small arrays, and center them
        max_bar_width = 35.0
        raw_bar_width = canvas_width / n if n > 0 else canvas_width
        if raw_bar_width > max_bar_width:
            bar_width = max_bar_width
            total_width = n * bar_width
            x_offset = (canvas_width - total_width) / 2.0
        else:
            bar_width = raw_bar_width
            x_offset = 0.0
        
        # Check for auxiliary memory buffer (Merge Sort visual mode)
        has_aux = (self.algorithm_name == "Merge Sort")
        aux_array = None
        if has_aux:
            aux_array = self.highlights.get("aux_array", None)
            if aux_array is None:
                aux_array = [None] * n
        
        # 2. Draw active recursion range background shading
        active_range = self.highlights.get("range", None)
        if active_range:
            low, high = active_range[0], active_range[1]
            x_start = x_offset + low * bar_width
            x_end = x_offset + (high + 1) * bar_width
            # Paint translucent light purple overlay for active partition range
            painter.fillRect(QRectF(x_start, 0, x_end - x_start, canvas_height), QColor(155, 89, 182, 18))

        # Set heights based on layout mode, centered vertically
        if has_aux:
            usable_height_main = min(canvas_height * 0.35, 180.0)
            usable_height_aux = min(canvas_height * 0.25, 120.0)
            total_block_height = usable_height_main + 45 + usable_height_aux + 25
            
            block_top = (canvas_height - total_block_height) / 2.0
            main_baseline = block_top + usable_height_main
            aux_baseline = main_baseline + 45 + usable_height_aux
        else:
            usable_height_main = min(canvas_height * 0.50, 250.0)
            usable_height_aux = 0
            total_block_height = usable_height_main + 25
            
            block_top = (canvas_height - total_block_height) / 2.0
            main_baseline = block_top + usable_height_main
            aux_baseline = 0

        # 3. Draw Main Array
        for i, val in enumerate(self.array):
            bar_height = (val / max_val) * usable_height_main
            
            # Determine x position
            x = x_offset + i * bar_width
            
            # Interpolate x if this bar is currently animating
            if self.anim_progress < 1.0 and i in self.anim_indices:
                idx_i, idx_j = self.anim_indices[0], self.anim_indices[1]
                t = self.anim_progress
                # Apply easeInOutCubic for smooth animated swaps
                if t < 0.5:
                    t_eased = 4 * t * t * t
                else:
                    t_eased = 1 - (-2 * t + 2) ** 3 / 2
                if i == idx_i:
                    x = x_offset + idx_j * bar_width + t_eased * (idx_i * bar_width - idx_j * bar_width)
                elif i == idx_j:
                    x = x_offset + idx_i * bar_width + t_eased * (idx_j * bar_width - idx_i * bar_width)

            # Base Y coordinates
            y = main_baseline - bar_height
            
            # Colors: vibrant, high-contrast for dark theme
            color = QColor("#4FC3F7") # Bright cyan for default
            
            if self.highlights:
                if i in self.highlights.get("swap", []):
                    color = QColor("#e74c3c") # Red for swapping
                elif i in self.highlights.get("compare", []):
                    color = QColor("#f39c12") # Orange for comparing
                elif i in self.highlights.get("pivot", []):
                    color = QColor("#9b59b6") # Purple for pivot
                elif i in self.highlights.get("sorted", []):
                    color = QColor("#2ecc71") # Green for completed
                elif i in self.highlights.get("left_sub", []):
                    color = QColor("#ffbe76") # Soft orange for left sub-array
                elif i in self.highlights.get("right_sub", []):
                    color = QColor("#c7ecee") # Soft ice blue for right sub-array
                elif i in self.highlights.get("smaller", []):
                    color = QColor("#a8e6cf") # Soft mint green for smaller elements
                elif i in self.highlights.get("larger", []):
                    color = QColor("#bdc3c7") # Medium gray for larger elements

            # Check if this element has been moved to the auxiliary array in Merge Sort
            if has_aux and aux_array[i] is not None:
                # Fade out elements that have been copied out to the buffer
                color = QColor(color)
                color.setAlpha(35) # highly translucent

            painter.setBrush(color)
            if i == self.hovered_idx:
                painter.setPen(QPen(QColor("#7fffd4"), 1.5))
            else:
                painter.setPen(Qt.NoPen)
            
            w = max(1.0, bar_width - 2.0)
            painter.drawRoundedRect(QRectF(x, y, w, bar_height), 4, 4)
            
            # Draw labels for main array
            if n <= 25:
                # Value label inside/above the bar
                painter.setPen(QColor("#1E1E1E"))
                font_val = QFont("Segoe UI", 10, QFont.Weight.Bold)
                painter.setFont(font_val)
                text_val = str(val)
                metrics = painter.fontMetrics()
                rect_val = metrics.boundingRect(text_val)
                
                # Check if faded out, adjust text color alpha
                if has_aux and aux_array[i] is not None:
                    text_color = QColor(30, 30, 30, 50)
                else:
                    text_color = QColor(30, 30, 30)
                    
                val_x = x + (w - rect_val.width()) / 2
                
                # Y label placement
                val_y = main_baseline - 8
                
                if bar_height > rect_val.height() + 10:
                    painter.setPen(text_color)
                    painter.drawText(int(val_x), int(val_y), text_val)
                else:
                    painter.setPen(QColor("#ffffff"))
                    painter.drawText(int(val_x), int(y - 5), text_val)
                
                # Index labels (Only drawn here if NOT split; if split, indices go below aux array)
                if not has_aux:
                    painter.setPen(QColor("#888888"))
                    font_idx = QFont("Segoe UI", 10, QFont.Weight.Bold)
                    painter.setFont(font_idx)
                    text_idx = str(i)
                    rect_idx = metrics.boundingRect(text_idx)
                    idx_x = x + (w - rect_idx.width()) / 2
                    idx_y = main_baseline + 18
                    painter.drawText(int(idx_x), int(idx_y), text_idx)

        # 4. Draw Auxiliary Buffer Array (Merge Sort only)
        if has_aux:
            # Draw label "Auxiliary Memory" divider
            painter.setPen(QPen(QColor("#333333"), 1, Qt.DotLine))
            painter.drawLine(0, main_baseline + 15, canvas_width, main_baseline + 15)
            
            painter.setPen(QColor("#888888"))
            font_title = QFont("Segoe UI", 9, QFont.Weight.Bold)
            painter.setFont(font_title)
            
            # Label based on active algorithm
            if self.algorithm_name == "Merge Sort":
                aux_title = "Auxiliary Array (Temp Buffer)"
            else:
                aux_title = "Auxiliary Array (Unused - In-place Sorting)"
            painter.drawText(10, int(main_baseline + 28), aux_title)
            
            for i, val in enumerate(aux_array):
                x = x_offset + i * bar_width
                w = max(1.0, bar_width - 2.0)
                
                if val is not None:
                    # Draw element filled in auxiliary buffer
                    bar_height_aux = (val / max_val) * usable_height_aux
                    y_aux = aux_baseline - bar_height_aux
                    
                    # Highlight active aux additions
                    if i in self.highlights.get("aux_active", []):
                        color_aux = QColor("#f39c12") # Orange active
                    else:
                        color_aux = QColor("#27ae60") # Green sorted merged
                    
                    painter.setBrush(color_aux)
                    painter.setPen(Qt.NoPen)
                    painter.drawRoundedRect(QRectF(x, y_aux, w, bar_height_aux), 4, 4)
                    
                    # Draw value text inside aux bar
                    if n <= 25:
                        painter.setPen(QColor("#ffffff"))
                        font_val = QFont("Segoe UI", 10, QFont.Weight.Bold)
                        painter.setFont(font_val)
                        text_val = str(val)
                        metrics = painter.fontMetrics()
                        rect_val = metrics.boundingRect(text_val)
                        val_x = x + (w - rect_val.width()) / 2
                        val_y = aux_baseline - 8
                        
                        if bar_height_aux > rect_val.height() + 10:
                            painter.drawText(int(val_x), int(val_y), text_val)
                        else:
                            painter.setPen(QColor("#ffffff"))
                            painter.drawText(int(val_x), int(y_aux - 5), text_val)
                else:
                    # Draw a dashed outline box representing empty auxiliary slot
                    painter.setPen(QPen(QColor("#555555"), 1, Qt.DashLine))
                    painter.setBrush(Qt.NoBrush)
                    painter.drawRoundedRect(QRectF(x + 1, aux_baseline - usable_height_aux, w - 2, usable_height_aux), 4, 4)
                
                # Draw index labels below the auxiliary array
                if n <= 25:
                    painter.setPen(QColor("#888888"))
                    font_idx = QFont("Segoe UI", 10, QFont.Weight.Bold)
                    painter.setFont(font_idx)
                    text_idx = str(i)
                    metrics = painter.fontMetrics()
                    rect_idx = metrics.boundingRect(text_idx)
                    idx_x = x + (w - rect_idx.width()) / 2
                    idx_y = aux_baseline + 18
                    painter.drawText(int(idx_x), int(idx_y), text_idx)

        # 5. Draw Horizontal Pivot Threshold Line (Quick Sort only)
        pivot_indices = self.highlights.get("pivot", [])
        if not has_aux and pivot_indices and active_range:
            pivot_idx = pivot_indices[0]
            pivot_val = self.array[pivot_idx]
            
            # Calculate pivot line Y position
            pivot_y = main_baseline - (pivot_val / max_val) * usable_height_main
            
            # Draw purple dashed threshold line across the active partition range
            painter.setPen(QPen(QColor("#bb86fc"), 1.8, Qt.DashLine))
            low, high = active_range[0], active_range[1]
            x_s = x_offset + low * bar_width
            x_e = x_offset + (high + 1) * bar_width
            painter.drawLine(x_s, pivot_y, x_e, pivot_y)
            
            # Optional label on top of threshold line
            painter.setPen(QColor("#bb86fc"))
            font_pivot = QFont("Segoe UI", 9, QFont.Weight.Bold)
            painter.setFont(font_pivot)
            painter.drawText(int(x_s + 5), int(pivot_y - 4), f"Pivot Threshold ({pivot_val})")

        # 6. Draw floating Tooltip Overlay when hovering a bar
        if self.hovered_idx != -1 and self.hovered_idx < len(self.array):
            i = self.hovered_idx
            val = self.array[i]
            x_bar = x_offset + i * bar_width
            w = max(1.0, bar_width - 2.0)
            
            # Position above the main array bar
            bar_height = (val / max_val) * usable_height_main
            y_bar = main_baseline - bar_height
            
            tooltip_w = 90.0
            tooltip_h = 44.0
            tooltip_x = x_bar + (w - tooltip_w) / 2.0
            tooltip_y = y_bar - tooltip_h - 10.0
            
            # Bound check
            if tooltip_x < 5:
                tooltip_x = 5
            elif tooltip_x + tooltip_w > canvas_width - 5:
                tooltip_x = canvas_width - tooltip_w - 5
                
            if tooltip_y < 5:
                tooltip_y = y_bar + 10.0 # Draw below if it overflows top
                
            # Draw rounded tooltip box with border
            painter.setPen(QPen(QColor("#7fffd4"), 1.2))
            painter.setBrush(QColor(18, 18, 18, 230))
            painter.drawRoundedRect(QRectF(tooltip_x, tooltip_y, tooltip_w, tooltip_h), 6, 6)
            
            # Content
            painter.setPen(QColor("#888888"))
            font_tt_title = QFont("Segoe UI", 8, QFont.Weight.Bold)
            painter.setFont(font_tt_title)
            painter.drawText(QRectF(tooltip_x, tooltip_y + 4, tooltip_w, 16), Qt.AlignCenter, f"Index {i}")
            
            painter.setPen(QColor("#7fffd4"))
            font_tt_val = QFont("Segoe UI", 9, QFont.Weight.Bold)
            painter.setFont(font_tt_val)
            painter.drawText(QRectF(tooltip_x, tooltip_y + 20, tooltip_w, 18), Qt.AlignCenter, f"Val: {val}")
