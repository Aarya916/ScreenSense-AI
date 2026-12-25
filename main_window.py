from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QStackedWidget,
    QFrame,
    QMessageBox,
)
from PySide6.QtCore import Qt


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

        # NAVIGATION BUTTONS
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
                lambda checked=False, i=index: self.pages.setCurrentIndex(i)
            )

            sidebar_layout.addWidget(button)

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