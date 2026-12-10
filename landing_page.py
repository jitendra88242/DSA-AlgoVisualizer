import time
from PySide6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, 
                               QLabel, QPushButton, QLineEdit, QScrollArea, QFrame, QComboBox, QGraphicsOpacityEffect)
from PySide6.QtCore import Qt, QRectF, QPropertyAnimation, QTimer, Signal
from PySide6.QtGui import QPainter, QColor, QFont, QPen, QBrush, QPainterPath

class CardPreviewWidget(QWidget):
    """
    Renders beautiful vector previews of various data structures and algorithms
    using QPainter to mimic the thumbnails seen on VisuAlgo.
    """
    def __init__(self, card_type, parent=None):
        super().__init__(parent)
        self.card_type = card_type
        self.setObjectName("preview")
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        w = self.width()
        h = self.height()
        
        # Round the top corners of the preview widget
        path = QPainterPath()
        path.addRoundedRect(QRectF(0, 0, w, h), 8, 8)
        painter.setClipPath(path)
        
        # Render based on card type
        if self.card_type == "array":
            self.draw_array(painter, w, h)
        elif self.card_type == "sorting":
            self.draw_sorting(painter, w, h)
        elif self.card_type == "bitmask":
            self.draw_bitmask(painter, w, h)
        elif self.card_type == "linked_list":
            self.draw_linked_list(painter, w, h)
        elif self.card_type == "binary_heap":
            self.draw_binary_heap(painter, w, h)
        elif self.card_type == "hash_table":
            self.draw_hash_table(painter, w, h)
        elif self.card_type == "bst":
            self.draw_bst(painter, w, h)
        elif self.card_type == "graph":
            self.draw_graph(painter, w, h)

    def draw_array(self, painter, w, h):
        # Sky blue background
        painter.fillRect(self.rect(), QColor("#6cb2eb"))
        
        # Draw cells
        grid_w, grid_h = 160, 40
        x = (w - grid_w) / 2
        y = (h - grid_h) / 2 - 10
        
        painter.setBrush(QColor("#ffffff"))
        painter.setPen(QPen(QColor("#000000"), 2))
        painter.drawRect(QRectF(x, y, grid_w, grid_h))
        
        cell_w = grid_w / 4
        for i in range(1, 4):
            painter.drawLine(x + i * cell_w, y, x + i * cell_w, y + grid_h)
            
        font = QFont("Segoe UI", 14, QFont.Weight.Bold)
        painter.setFont(font)
        painter.setPen(QColor("#000000"))
        
        # Write array values
        painter.drawText(QRectF(x, y, cell_w, grid_h), Qt.AlignCenter, "2")
        painter.drawText(QRectF(x + cell_w, y, cell_w, grid_h), Qt.AlignCenter, "5")
        painter.drawText(QRectF(x + 2 * cell_w, y, cell_w, grid_h), Qt.AlignCenter, "1")
        
        # Draw indices
        font_idx = QFont("Segoe UI", 10, QFont.Weight.Bold)
        painter.setFont(font_idx)
        painter.setPen(QColor("#d9534f"))
        for i in range(4):
            idx_rect = QRectF(x + i * cell_w, y + grid_h + 2, cell_w, 20)
            painter.drawText(idx_rect, Qt.AlignCenter, str(i))

    def draw_sorting(self, painter, w, h):
        # Green background
        painter.fillRect(self.rect(), QColor("#2ecc71"))
        
        # Draw 5 vertical bars representing sorting elements
        bar_vals = [0.4, 0.7, 0.5, 0.9, 0.3]
        gap = 8
        total_gaps_w = gap * 6
        usable_w = w - total_gaps_w
        bar_w = usable_w / len(bar_vals)
        
        painter.setBrush(QColor("#ffffff"))
        painter.setPen(Qt.NoPen)
        
        for i, val in enumerate(bar_vals):
            bar_h = val * (h - 60)
            bx = gap + i * (bar_w + gap) + 15
            by = h - bar_h - 25
            painter.drawRoundedRect(QRectF(bx, by, bar_w, bar_h), 4, 4)

    def draw_bitmask(self, painter, w, h):
        # Olive green background
        painter.fillRect(self.rect(), QColor("#8ea93b"))
        
        grid_w, grid_h = 150, 90
        x = (w - grid_w) / 2
        y = (h - grid_h) / 2
        
        cell_w = 40
        cell_h = 25
        gap_y = 5
        gap_x = 10
        
        font = QFont("Segoe UI", 12, QFont.Weight.Bold)
        painter.setFont(font)
        
        # Row 1 (center col)
        painter.setPen(QColor("#617329"))
        painter.setBrush(QColor("#a4bf4d"))
        painter.drawRect(QRectF(x + cell_w + gap_x, y, cell_w, cell_h))
        painter.setPen(QColor("#ffffff"))
        painter.drawText(QRectF(x + cell_w + gap_x, y, cell_w, cell_h), Qt.AlignCenter, "0")
        
        # Row 2 (3 columns)
        for i in range(3):
            rx = x + i * (cell_w + gap_x)
            ry = y + cell_h + gap_y
            painter.setPen(QColor("#617329"))
            painter.setBrush(QColor("#a4bf4d"))
            painter.drawRect(QRectF(rx, ry, cell_w, cell_h))
            painter.setPen(QColor("#ffffff"))
            painter.drawText(QRectF(rx, ry, cell_w, cell_h), Qt.AlignCenter, "0")
            
        # Row 3 (3 columns)
        for i in range(3):
            rx = x + i * (cell_w + gap_x)
            ry = y + 2 * (cell_h + gap_y)
            painter.setPen(QColor("#617329"))
            painter.setBrush(QColor("#a4bf4d"))
            painter.drawRect(QRectF(rx, ry, cell_w, cell_h))
            painter.setPen(QColor("#ffffff"))
            painter.drawText(QRectF(rx, ry, cell_w, cell_h), Qt.AlignCenter, "0")

    def draw_linked_list(self, painter, w, h):
        # Dark Blue background
        painter.fillRect(self.rect(), QColor("#34495e"))
        
        node_w, node_h = 35, 30
        x1 = 40
        x2 = 120
        x3 = 190
        y = h / 2 - 10
        
        # H and T label cards
        painter.setPen(QColor("#ffffff"))
        font_lbl = QFont("Segoe UI", 9, QFont.Weight.Bold)
        painter.setFont(font_lbl)
        painter.drawRect(QRectF(x1 - 15, y - 25, 14, 14))
        painter.drawText(QRectF(x1 - 15, y - 25, 14, 14), Qt.AlignCenter, "H")
        
        painter.drawRect(QRectF(x3 + 10, y + 30, 14, 14))
        painter.drawText(QRectF(x3 + 10, y + 30, 14, 14), Qt.AlignCenter, "T")
        
        # Draw node blocks
        painter.setPen(QPen(QColor("#ffffff"), 2))
        painter.setBrush(QColor("#2980b9"))
        
        # Nodes
        for start_x in [x1, x2, x3]:
            painter.drawRect(QRectF(start_x, y, node_w, node_h))
            painter.drawLine(start_x + node_w - 10, y, start_x + node_w - 10, y + node_h)
            
        # Draw link lines and arrowheads
        # H to Node 1
        painter.drawLine(x1 - 8, y - 10, x1 + 10, y)
        # Node 1 to 2
        painter.drawLine(x1 + node_w - 5, y + node_h/2, x2, y + node_h/2)
        painter.drawLine(x2 - 5, y + node_h/2 - 4, x2, y + node_h/2)
        painter.drawLine(x2 - 5, y + node_h/2 + 4, x2, y + node_h/2)
        # Node 2 to 3
        painter.drawLine(x2 + node_w - 5, y + node_h/2, x3, y + node_h/2)
        painter.drawLine(x3 - 5, y + node_h/2 - 4, x3, y + node_h/2)
        painter.drawLine(x3 - 5, y + node_h/2 + 4, x3, y + node_h/2)
        # Node 3 to T
        painter.drawLine(x3 + node_w - 5, y + node_h/2, x3 + 17, y + 30)

    def draw_binary_heap(self, painter, w, h):
        # Turquoise background
        painter.fillRect(self.rect(), QColor("#1abc9c"))
        
        cx, cy = w/2, 40
        r = 10
        
        root_pt = (cx, cy)
        left_pt = (cx - 40, cy + 45)
        right_pt = (cx + 40, cy + 45)
        left_left_pt = (cx - 60, cy + 90)
        left_right_pt = (cx - 20, cy + 90)
        
        # Draw node connection lines
        painter.setPen(QPen(QColor("#ffffff"), 2))
        painter.drawLine(root_pt[0], root_pt[1], left_pt[0], left_pt[1])
        painter.drawLine(root_pt[0], root_pt[1], right_pt[0], right_pt[1])
        painter.drawLine(left_pt[0], left_pt[1], left_left_pt[0], left_left_pt[1])
        painter.drawLine(left_pt[0], left_pt[1], left_right_pt[0], left_right_pt[1])
        
        # Draw circle nodes
        painter.setBrush(QColor("#ffffff"))
        painter.setPen(QPen(QColor("#1abc9c"), 1))
        
        for pt in [root_pt, left_pt, right_pt, left_left_pt, left_right_pt]:
            painter.drawEllipse(pt[0] - r, pt[1] - r, 2*r, 2*r)

    def draw_hash_table(self, painter, w, h):
        # Coral Red background
        painter.fillRect(self.rect(), QColor("#e74c3c"))
        
        box_w, box_h = 35, 25
        start_x = 50
        start_y = 20
        gap_y = 6
        
        painter.setPen(QPen(QColor("#ffffff"), 2))
        painter.setBrush(QColor("#c0392b"))
        
        for i in range(4):
            y = start_y + i * (box_h + gap_y)
            painter.drawRect(QRectF(start_x, y, box_w, box_h))
            
            painter.setPen(QColor("#ffffff"))
            font = QFont("Segoe UI", 10, QFont.Weight.Bold)
            painter.setFont(font)
            painter.drawText(QRectF(start_x, y, box_w, box_h), Qt.AlignCenter, str(i))
            
            # Chained mapping arrow for indices 1 and 3
            if i == 1 or i == 3:
                arrow_start_x = start_x + box_w
                arrow_y = y + box_h / 2
                painter.setPen(QPen(QColor("#ffffff"), 2))
                painter.drawLine(arrow_start_x, arrow_y, arrow_start_x + 30, arrow_y)
                painter.drawLine(arrow_start_x + 30, arrow_y - 4, arrow_start_x + 30, arrow_y + 4)
                
                painter.setBrush(QColor("#f39c12"))
                painter.drawRect(QRectF(arrow_start_x + 30, y, 60, box_h))
                
                painter.setPen(QColor("#ffffff"))
                font_node = QFont("Segoe UI", 8, QFont.Weight.Bold)
                painter.setFont(font_node)
                node_text = "Key1" if i == 1 else "Key2"
                painter.drawText(QRectF(arrow_start_x + 30, y, 60, box_h), Qt.AlignCenter, node_text)
                
                painter.setPen(QPen(QColor("#ffffff"), 2))
                painter.setBrush(QColor("#c0392b"))

    def draw_bst(self, painter, w, h):
        # Purple background
        painter.fillRect(self.rect(), QColor("#9b59b6"))
        
        cx, cy = w/2, 45
        r = 14
        
        root_pt = (cx, cy)
        left_pt = (cx - 45, cy + 50)
        right_pt = (cx + 45, cy + 50)
        
        # Connect nodes
        painter.setPen(QPen(QColor("#ffffff"), 2))
        painter.drawLine(root_pt[0], root_pt[1], left_pt[0], left_pt[1])
        painter.drawLine(root_pt[0], root_pt[1], right_pt[0], right_pt[1])
        
        for pt, val in [(root_pt, "10"), (left_pt, "5"), (right_pt, "15")]:
            painter.setBrush(QColor("#ffffff"))
            painter.setPen(Qt.NoPen)
            painter.drawEllipse(pt[0] - r, pt[1] - r, 2*r, 2*r)
            
            # Value text inside circles
            painter.setPen(QColor("#9b59b6"))
            font = QFont("Segoe UI", 10, QFont.Weight.Bold)
            painter.setFont(font)
            painter.drawText(QRectF(pt[0] - r, pt[1] - r, 2*r, 2*r), Qt.AlignCenter, val)

    def draw_graph(self, painter, w, h):
        # Pink background
        painter.fillRect(self.rect(), QColor("#ff7675"))
        
        r = 10
        pts = [
            (w/2, 35),
            (w/2 - 45, 80),
            (w/2 + 45, 80),
            (w/2, 125)
        ]
        
        painter.setPen(QPen(QColor("#ffffff"), 2))
        # Complete network lines
        painter.drawLine(pts[0][0], pts[0][1], pts[1][0], pts[1][1])
        painter.drawLine(pts[0][0], pts[0][1], pts[2][0], pts[2][1])
        painter.drawLine(pts[1][0], pts[1][1], pts[3][0], pts[3][1])
        painter.drawLine(pts[2][0], pts[2][1], pts[3][0], pts[3][1])
        painter.drawLine(pts[1][0], pts[1][1], pts[2][0], pts[2][1])
        
        painter.setBrush(QColor("#ffffff"))
        painter.setPen(QPen(QColor("#ff7675"), 1))
        
        for pt in pts:
            painter.drawEllipse(pt[0] - r, pt[1] - r, 2*r, 2*r)


class AlgorithmCard(QFrame):
    """
    Custom card element representing a VisuAlgo module. Handles hover effects,
    clicking triggers, and layouts tags under titles.
    """
    clicked = Signal(str)
    
    def __init__(self, title, card_type, tags, color_theme, parent=None):
        super().__init__(parent)
        self.title = title
        self.card_type = card_type
        self.tags = tags
        self.color_theme = color_theme
        self.hovered = False
        
        self.setFrameShape(QFrame.StyledPanel)
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedSize(260, 310)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # 1. Top Part: Diagram Preview
        self.preview = CardPreviewWidget(card_type, self)
        self.preview.setFixedHeight(170)
        layout.addWidget(self.preview)
        
        # 2. Bottom Part: Card Information
        self.info_panel = QFrame(self)
        self.info_panel.setObjectName("info_panel")
        info_layout = QVBoxLayout(self.info_panel)
        info_layout.setContentsMargins(15, 12, 15, 12)
        info_layout.setSpacing(8)
        
        # Card Header: Title + Badges
        header_layout = QHBoxLayout()
        header_layout.setSpacing(6)
        
        self.lbl_title = QLabel(title)
        self.lbl_title.setStyleSheet("font-size: 14px; font-weight: bold; color: #ffffff;")
        header_layout.addWidget(self.lbl_title)
        
        self.lbl_training = QLabel("Training")
        self.lbl_training.setStyleSheet(
            "background-color: #ffd200; color: #000000; font-size: 9px; font-weight: 800; "
            "border-radius: 3px; padding: 2px 5px;"
        )
        header_layout.addWidget(self.lbl_training, 0, Qt.AlignRight | Qt.AlignVCenter)
        
        self.lbl_edit = QLabel("📝")
        self.lbl_edit.setStyleSheet("font-size: 11px;")
        header_layout.addWidget(self.lbl_edit, 0, Qt.AlignRight | Qt.AlignVCenter)
        
        info_layout.addLayout(header_layout)
        
        # Tags List
        tags_layout = QHBoxLayout()
        tags_layout.setSpacing(4)
        tags_layout.setAlignment(Qt.AlignLeft)
        
        for tag in tags[:4]:
            lbl_tag = QLabel(tag)
            lbl_tag.setStyleSheet(
                "background-color: #2b2b35; color: #a5a5b0; font-size: 9px; "
                "font-weight: 600; border-radius: 3px; padding: 2px 6px;"
            )
            tags_layout.addWidget(lbl_tag)
            
        info_layout.addLayout(tags_layout)
        layout.addWidget(self.info_panel)
        
        self.update_styles()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.clicked.emit(self.title)
            
    def enterEvent(self, event):
        self.hovered = True
        self.update_styles()
        
    def leaveEvent(self, event):
        self.hovered = False
        self.update_styles()
        
    def update_styles(self):
        if self.hovered:
            # Active glowing colored border
            self.setStyleSheet(f"""
                AlgorithmCard {{
                    background-color: #23232a;
                    border: 2px solid {self.color_theme};
                    border-radius: 8px;
                }}
                QFrame#info_panel {{
                    background-color: #23232a;
                    border-bottom-left-radius: 6px;
                    border-bottom-right-radius: 6px;
                }}
            """)
        else:
            self.setStyleSheet(f"""
                AlgorithmCard {{
                    background-color: #1e1e24;
                    border: 1px solid #333333;
                    border-radius: 8px;
                }}
                QFrame#info_panel {{
                    background-color: #16161c;
                    border-bottom-left-radius: 7px;
                    border-bottom-right-radius: 7px;
                }}
            """)


class ToastNotification(QFrame):
    """
    Sleek, transparent dark notification banner that overlays and fades in/out.
    """
    def __init__(self, message, parent):
        super().__init__(parent)
        self.setStyleSheet("""
            QFrame {
                background-color: rgba(24, 24, 30, 245);
                border: 1.5px solid #ffd200;
                border-radius: 6px;
            }
            QLabel {
                color: #ffffff;
                font-family: "Segoe UI", sans-serif;
                font-size: 13px;
                font-weight: bold;
                background: transparent;
                border: none;
            }
        """)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(18, 12, 18, 12)
        
        self.lbl = QLabel("⚠️  " + message)
        layout.addWidget(self.lbl)
        
        self.effect = QGraphicsOpacityEffect(self)
        self.setGraphicsEffect(self.effect)
        self.effect.setOpacity(0.0)
        
        self.anim = QPropertyAnimation(self.effect, b"opacity")
        self.anim.setDuration(400)
        
        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.fade_out)

    def show_toast(self):
        parent_rect = self.parent().rect()
        self.adjustSize()
        x = (parent_rect.width() - self.width()) / 2
        y = parent_rect.height() - self.height() - 50
        self.setGeometry(x, y, self.width(), self.height())
        self.raise_()
        self.show()
        
        self.anim.setStartValue(0.0)
        self.anim.setEndValue(1.0)
        self.anim.start()
        
        self.timer.start(2500)

    def fade_out(self):
        self.anim.setStartValue(1.0)
        self.anim.setEndValue(0.0)
        self.anim.finished.connect(self.hide)
        self.anim.start()


class LandingPageWidget(QWidget):
    """
    The VisuAlgo replica homepage module.
    """
    sorting_selected = Signal()
    array_selected = Signal()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent_window = parent
        
        # Primary Layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # ==============================================================
        # 1. FIXED TOP HEADER BAR
        # ==============================================================
        header = QFrame(self)
        header.setFixedHeight(55)
        header.setStyleSheet("background-color: #0c0d12; border-bottom: 1.5px solid #23232a;")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(20, 0, 20, 0)
        
        # VisuAlgo Logo (Left)
        logo_layout = QHBoxLayout()
        logo_layout.setSpacing(2)
        
        lbl_logo_visu = QLabel("VISU")
        lbl_logo_visu.setStyleSheet("color: #7fffd4; font-family: 'Segoe UI', sans-serif; font-size: 16px; font-weight: 900;")
        lbl_logo_algo = QLabel("ALGO")
        lbl_logo_algo.setStyleSheet("color: #ffffff; font-family: 'Segoe UI', sans-serif; font-size: 16px; font-weight: 900;")
        lbl_logo_dot = QLabel(".net")
        lbl_logo_dot.setStyleSheet("color: #888888; font-family: 'Segoe UI', sans-serif; font-size: 16px; font-weight: 900;")
        lbl_logo_lang = QLabel("/ en")
        lbl_logo_lang.setStyleSheet("color: #7fffd4; font-family: 'Segoe UI', sans-serif; font-size: 13px; font-weight: 600; padding-left: 5px;")
        
        logo_layout.addWidget(lbl_logo_visu)
        logo_layout.addWidget(lbl_logo_algo)
        logo_layout.addWidget(lbl_logo_dot)
        logo_layout.addWidget(lbl_logo_lang)
        logo_layout.addStretch()
        header_layout.addLayout(logo_layout)
        
        # Language Selector & Login (Right)
        right_header_layout = QHBoxLayout()
        right_header_layout.setSpacing(15)
        
        combo_lang = QComboBox()
        combo_lang.addItems(["en", "es", "zh", "de"])
        combo_lang.setFixedWidth(60)
        combo_lang.setStyleSheet("""
            QComboBox {
                background-color: #16161c;
                color: #e0e0e0;
                border: 1px solid #333333;
                border-radius: 4px;
                padding: 3px 6px;
                font-weight: bold;
            }
            QComboBox::drop-down { border: none; }
        """)
        right_header_layout.addWidget(combo_lang)
        
        btn_login = QPushButton("LOGIN")
        btn_login.setStyleSheet("""
            QPushButton {
                border: 1.5px solid #2ecc71;
                color: #2ecc71;
                font-family: 'Segoe UI', sans-serif;
                font-size: 11px;
                font-weight: 800;
                background-color: transparent;
                padding: 5px 15px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: rgba(46, 204, 113, 0.15);
            }
        """)
        right_header_layout.addWidget(btn_login)
        header_layout.addLayout(right_header_layout)
        
        main_layout.addWidget(header)
        
        # ==============================================================
        # 2. SCROLLABLE HOMEPAGE CONTENT
        # ==============================================================
        scroll_area = QScrollArea(self)
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("QScrollArea { border: none; background-color: #121212; }")
        
        scroll_content = QWidget()
        scroll_content.setStyleSheet("background-color: #121212;")
        content_layout = QVBoxLayout(scroll_content)
        content_layout.setContentsMargins(40, 20, 40, 40)
        content_layout.setSpacing(10)
        
        # Middle Title Banner
        banner_layout = QVBoxLayout()
        banner_layout.setSpacing(5)
        banner_layout.setAlignment(Qt.AlignCenter)
        
        lbl_banner_title = QLabel("VISUALGO.net")
        lbl_banner_title.setStyleSheet("color: #ffffff; font-family: 'Segoe UI', Arial Black; font-size: 38px; font-weight: 900;")
        lbl_banner_title.setAlignment(Qt.AlignCenter)
        
        lbl_banner_subtitle = QLabel("visualising data structures and algorithms through animation")
        lbl_banner_subtitle.setStyleSheet("color: #888888; font-family: 'Segoe UI', sans-serif; font-size: 13px; font-style: italic; font-weight: 500;")
        lbl_banner_subtitle.setAlignment(Qt.AlignCenter)
        
        banner_layout.addWidget(lbl_banner_title)
        banner_layout.addWidget(lbl_banner_subtitle)
        content_layout.addLayout(banner_layout)
        
        # Search Bar Area
        search_layout = QHBoxLayout()
        search_layout.setAlignment(Qt.AlignCenter)
        search_layout.setSpacing(6)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search...")
        self.search_input.setFixedWidth(300)
        self.search_input.setFixedHeight(35)
        self.search_input.setStyleSheet("""
            QLineEdit {
                background-color: #1e1e24;
                color: #ffffff;
                border: 1px solid #333333;
                border-radius: 4px;
                padding-left: 12px;
                font-size: 13px;
            }
            QLineEdit:focus {
                border: 1px solid #7fffd4;
            }
        """)
        self.search_input.textChanged.connect(self.filter_cards)
        search_layout.addWidget(self.search_input)
        
        btn_search_arrow = QPushButton("▼")
        btn_search_arrow.setFixedSize(35, 35)
        btn_search_arrow.setStyleSheet("""
            QPushButton {
                background-color: #8ea93b;
                color: #ffffff;
                border: none;
                border-radius: 4px;
                font-size: 12px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #9ab447;
            }
        """)
        search_layout.addWidget(btn_search_arrow)
        content_layout.addLayout(search_layout)
        
        # NUS Branding Text
        lbl_nus = QLabel("<b>NUS</b> Computing<br><a style='color:#7fffd4; text-decoration:none;' href='#'>Featured story: Visualizing Algorithms with a Click</a>")
        lbl_nus.setStyleSheet("color: #a0a0a5; font-size: 11px; font-family: sans-serif; line-height: 1.4;")
        lbl_nus.setAlignment(Qt.AlignCenter)
        content_layout.addWidget(lbl_nus)
        
        # Sponsor description matching visualgo homepage
        lbl_funding = QLabel(
            "<b>Optiver Δ</b><br>DSA AlgoVisualizer project is funded to explore new Information Visualization techniques, perhaps AI-assisted."
        )
        lbl_funding.setStyleSheet("""
            QLabel {
                color: #888888;
                font-size: 11px;
                font-family: sans-serif;
                background-color: #16161c;
                border: 1px solid #23232a;
                border-radius: 6px;
                padding: 10px;
                margin-top: 10px;
                margin-bottom: 20px;
            }
        """)
        lbl_funding.setAlignment(Qt.AlignCenter)
        lbl_funding.setFixedWidth(600)
        content_layout.addWidget(lbl_funding, 0, Qt.AlignCenter)
        
        # GRID OF CARDS
        self.grid_widget = QWidget()
        self.grid_layout = QGridLayout(self.grid_widget)
        self.grid_layout.setSpacing(25)
        self.grid_layout.setContentsMargins(10, 10, 10, 10)
        
        # Card Data: (title, card_type, tags, color_theme)
        card_data = [
            ("Array", "array", ["cs1010", "it5003", "cs2040", "cs3230"], "#6cb2eb"),
            ("Sorting", "sorting", ["array", "algorithm", "bubble", "select"], "#2ecc71"),
            ("Bitmask", "bitmask", ["bit manipulation", "set", "cs3233"], "#8ea93b"),
            ("Linked List", "linked_list", ["stack", "queue", "doubly", "deque"], "#34495e"),
            ("Binary Heap", "binary_heap", ["priority queue", "recursive", "it5003"], "#1abc9c"),
            ("Hash Table", "hash_table", ["hash", "collision", "chaining"], "#e74c3c"),
            ("Binary Search Tree", "bst", ["bst", "avl", "traversal"], "#9b59b6"),
            ("Graph DS", "graph", ["graph", "dfs", "bfs", "mst", "sssp"], "#ff7675")
        ]
        
        self.cards = []
        
        cols = 3
        for index, data in enumerate(card_data):
            title, card_type, tags, color_theme = data
            card = AlgorithmCard(title, card_type, tags, color_theme, self)
            card.clicked.connect(self.handle_card_click)
            self.cards.append(card)
            
            row = index // cols
            col = index % cols
            self.grid_layout.addWidget(card, row, col)
            
        content_layout.addWidget(self.grid_widget, 0, Qt.AlignCenter)
        
        # Add bottom spacing so grid does not distort
        content_layout.addStretch()
        
        scroll_area.setWidget(scroll_content)
        main_layout.addWidget(scroll_area)
        
        # Create single instance toast
        self.toast = ToastNotification("", self)
        self.toast.hide()

    def handle_card_click(self, title):
        if title == "Sorting":
            self.sorting_selected.emit()
        elif title == "Array":
            self.array_selected.emit()
        else:
            self.toast.lbl.setText(f"⚠️  {title} is coming soon! Try the 'Sorting' or 'Array' module.")
            self.toast.show_toast()

    def filter_cards(self, text):
        text = text.lower().strip()
        for card in self.cards:
            match = text in card.title.lower() or any(text in tag.lower() for tag in card.tags)
            if match or not text:
                card.show()
            else:
                card.hide()
