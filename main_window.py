import sys

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QPushButton,
    QStackedWidget,
    QFrame,

)
from PySide6.QtCore import Qt

from PySide6.QtWidgets import QFileDialog
from scanner import scan_folder


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("ScreenSense AI")
        self.setMinimumSize(1000, 650)
        self.resize(1280, 800)

        self.setup_ui()
        self.statusBar().showMessage("Ready | ScreenSense AI")

    def setup_ui(self):

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # SIDEBAR
        sidebar = QFrame()
        sidebar.setFixedWidth(230)
        sidebar.setStyleSheet("""
            QFrame {
                background-color: #151922;
            }
        """)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(15, 25, 15, 15)
        sidebar_layout.setSpacing(12)

        title = QLabel("ScreenSense AI")
        title.setStyleSheet("""
            color: white;
            font-size: 21px;
            font-weight: bold;
            padding: 10px;
        """)

        sidebar_layout.addWidget(title)

        # NAVIGATION
        self.pages = QStackedWidget()

        self.navigation = [
            "Dashboard",
            "Gallery",
            "Duplicates",
            "OCR Search",
            "AI Search",
            "Statistics",
            "Settings",
        ]

        for index, name in enumerate(self.navigation):

            button = QPushButton(name)
            button.setCursor(Qt.CursorShape.PointingHandCursor)

            button.setStyleSheet("""
                QPushButton {
                    color: #cbd5e1;
                    background-color: transparent;
                    border: none;
                    padding: 13px;
                    text-align: left;
                    font-size: 14px;
                    border-radius: 6px;
                }

                QPushButton:hover {
                    background-color: #293244;
                    color: white;
                }
            """)

            button.clicked.connect(
                lambda checked=False, i=index:
                self.pages.setCurrentIndex(i)
            )

            sidebar_layout.addWidget(button)

            if name == "Dashboard":
                self.pages.addWidget(self.create_dashboard())
            else:
                self.pages.addWidget(self.create_page(name))

        sidebar_layout.addStretch()

        # MAIN CONTENT
        content_layout = QVBoxLayout()
        content_layout.setContentsMargins(30, 30, 30, 30)
        content_layout.addWidget(self.pages)

        main_layout.addWidget(sidebar)
        main_layout.addLayout(content_layout)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #0d1117;
            }
        """)

    def create_page(self, name):

        page = QWidget()
        layout = QVBoxLayout(page)

        heading = QLabel(name)
        heading.setStyleSheet("""
            color: white;
            font-size: 28px;
            font-weight: bold;
        """)

        description = QLabel(
            f"Welcome to the {name} section of ScreenSense AI."
        )

        description.setStyleSheet("""
            color: #94a3b8;
            font-size: 14px;
        """)

        layout.addWidget(heading)
        layout.addWidget(description)
        layout.addStretch()

        return page

    def create_dashboard(self):

        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(20)

        # HEADING
        heading = QLabel("Dashboard")
        heading.setStyleSheet("""
            color: white;
            font-size: 28px;
            font-weight: bold;
        """)

        subtitle = QLabel(
            "Your screenshot management overview"
        )
        subtitle.setStyleSheet(
            "color: #94a3b8; font-size: 14px;"
        )

        layout.addWidget(heading)
        layout.addWidget(subtitle)

        # STATISTICS CARDS
        grid = QGridLayout()
        grid.setSpacing(15)

        stats = [
            ("Total Screenshots", "0"),
            ("Duplicates Found", "0"),
            ("Storage Used", "0 MB"),
            ("Last Scan", "Not scanned"),
        ]

        for index, (title, value) in enumerate(stats):

            card = QFrame()
            card.setStyleSheet("""
                QFrame {
                    background-color: #1c2431;
                    border-radius: 12px;
                }
            """)

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(18, 18, 18, 18)

            title_label = QLabel(title)
            title_label.setStyleSheet(
                "color: #94a3b8; font-size: 13px;"
            )

            value_label = QLabel(value)
            value_label.setStyleSheet("""
                color: white;
                font-size: 25px;
                font-weight: bold;
            """)

            card_layout.addWidget(title_label)
            card_layout.addWidget(value_label)

            grid.addWidget(card, index // 2, index % 2)

        layout.addLayout(grid)

        # QUICK ACTIONS
        actions_heading = QLabel("Quick Actions")
        actions_heading.setStyleSheet("""
            color: white;
            font-size: 20px;
            font-weight: bold;
        """)

        layout.addWidget(actions_heading)

        scan_button = QPushButton("Scan Screenshot Folder")
        scan_button.clicked.connect(self.start_scan)
        gallery_button = QPushButton("Open Gallery")

        for button in [scan_button, gallery_button]:

            button.setMinimumHeight(45)
            button.setCursor(Qt.CursorShape.PointingHandCursor)

            button.setStyleSheet("""
                QPushButton {
                    background-color: #2563eb;
                    color: white;
                    border: none;
                    border-radius: 8px;
                    font-size: 14px;
                    padding: 10px;
                }

                QPushButton:hover {
                    background-color: #1d4ed8;
                }
            """)

            layout.addWidget(button)

        # RECENT ACTIVITY
        activity_heading = QLabel("Recent Activity")
        activity_heading.setStyleSheet("""
            color: white;
            font-size: 20px;
            font-weight: bold;
        """)

        activity = QLabel("No recent activity yet.")
        activity.setStyleSheet(
            "color: #94a3b8;"
        )

        layout.addWidget(activity_heading)
        layout.addWidget(activity)
        layout.addStretch()

        return page
    def start_scan(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Screenshot Folder"
        )

        if not folder:
            return

        self.statusBar().showMessage("Scanning folder...")

        images = scan_folder(folder)

        self.statusBar().showMessage(
            f"Scan complete | {len(images)} images found"
        )

        QMessageBox.information(
            self,
            "Scan Complete",
            f"Successfully scanned folder.\n\n"
            f"Images found: {len(images)}"
        )