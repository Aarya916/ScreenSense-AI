from os import name
import sys
from unicodedata import name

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
    QFileDialog,
    QMessageBox,
    QScrollArea,
    QDialog,
)
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QPixmap, QIcon

from scanner import scan_folder
from duplicate_detector import find_duplicates
from similarity_detector import find_similar_images


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("ScreenSense AI")
        self.setMinimumSize(1000, 650)
        self.resize(1280, 800)

        # Store scanned image paths
        self.scanned_images = []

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
        sidebar.setStyleSheet(
            "QFrame { background-color: #151922; }"
        )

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

            elif name == "Gallery":
                self.pages.addWidget(self.create_gallery())

            elif name == "Duplicates":
                self.pages.addWidget(self.create_duplicates_page())

            else:
                self.pages.addWidget(self.create_page(name))

        sidebar_layout.addStretch()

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
    def create_duplicates_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)

        title = QLabel("Duplicate Detection")
        title.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
            color: white;
        """)

        description = QLabel(
            "Find identical screenshots using SHA-256 hashing."
        )

        self.duplicates_summary = QLabel(
            "Scan a screenshot folder first."
        )

        scan_button = QPushButton("Find Duplicates")
        scan_button.clicked.connect(self.show_duplicates)

        similar_button = QPushButton("Find Similar Images")
        similar_button.clicked.connect(self.show_similar_images)

        self.duplicates_scroll = QScrollArea()
        self.duplicates_scroll.setWidgetResizable(True)

        self.duplicates_container = QWidget()
        self.duplicates_results_layout = QVBoxLayout(
            self.duplicates_container
        )

        self.duplicates_scroll.setWidget(
            self.duplicates_container
        )

        layout.addWidget(title)
        layout.addWidget(description)
        layout.addWidget(self.duplicates_summary)
        layout.addWidget(scan_button)
        layout.addWidget(self.duplicates_scroll)

        return page

    def show_duplicates(self):

        # Clear previous results
        while self.duplicates_results_layout.count():
            item = self.duplicates_results_layout.takeAt(0)

            widget = item.widget()

            if widget:
                widget.deleteLater()

        if not self.scanned_images:
            self.duplicates_summary.setText(
                "Please scan a screenshot folder first."
            )
            return

        duplicates = find_duplicates(self.scanned_images)

        if not duplicates:
            self.duplicates_summary.setText(
                "No exact duplicates found."
            )
            return

        total_files = sum(
            len(paths) for paths in duplicates.values()
        )

        self.duplicates_summary.setText(
            f"Found {len(duplicates)} duplicate groups "
            f"containing {total_files} files."
        )

        for number, (file_hash, paths) in enumerate(
            duplicates.items(), start=1
        ):

            card = QFrame()
            card.setStyleSheet("""
                QFrame {
                    background-color: #252936;
                    border-radius: 10px;
                    padding: 10px;
                }
            """)

            card_layout = QVBoxLayout(card)

            heading = QLabel(
                f"Duplicate Group {number}"
            )

            heading.setStyleSheet("""
                font-size: 16px;
                font-weight: bold;
                color: #64D8FF;
            """)

            card_layout.addWidget(heading)

            for path in paths:
                file_label = QLabel(str(path))
                file_label.setWordWrap(True)
                file_label.setTextInteractionFlags(
                    Qt.TextInteractionFlag.TextSelectableByMouse
                )

                card_layout.addWidget(file_label)

            self.duplicates_results_layout.addWidget(card)

        self.duplicates_results_layout.addStretch()
    def show_similar_images(self):

    # Clear previous results
        while self.duplicates_results_layout.count():
            item = self.duplicates_results_layout.takeAt(0)

        widget = item.widget()

        if widget:
            widget.deleteLater()

        if not self.scanned_images:
            self.duplicates_summary.setText(
            "Please scan a screenshot folder first."
        )
        return

        similar_pairs = find_similar_images(
            self.scanned_images,
            threshold=5
        )

        if not similar_pairs:
            self.duplicates_summary.setText(
                "No visually similar images found."
            )
            return

        self.duplicates_summary.setText(
            f"Found {len(similar_pairs)} similar image pairs."
        )

        for number, pair in enumerate(similar_pairs, start=1):
            self.duplicates_summary.setText(
                f"Found {len(similar_pairs)} similar image pairs."
            )

        for number, pair in enumerate(similar_pairs, start=1):

            card = QFrame()

            card.setStyleSheet("""
                QFrame {
                    background-color: #252936;
                    border-radius: 10px;
                    padding: 10px;
                }
            """)

            card_layout = QVBoxLayout(card)

            heading = QLabel(f"Similar Image Pair {number}")

            heading.setStyleSheet("""
                font-size: 16px;
                font-weight: bold;
                color: #64D8FF;
            """)

            image1 = QLabel(f"Image 1: {pair['image1']}")
            image2 = QLabel(f"Image 2: {pair['image2']}")
            distance = QLabel(
                f"Perceptual distance: {pair['distance']}"
            )

            for label in (image1, image2, distance):
                label.setWordWrap(True)

            card_layout.addWidget(heading)
            card_layout.addWidget(image1)
            card_layout.addWidget(image2)
            card_layout.addWidget(distance)

            self.duplicates_results_layout.addWidget(card)
            
        self.duplicates_results_layout.addStretch()

    # DASHBOARD
    def create_dashboard(self):

        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(20)

        heading = QLabel("Dashboard")
        heading.setStyleSheet("""
            color: white;
            font-size: 28px;
            font-weight: bold;
        """)

        subtitle = QLabel(
            "Your screenshot management overview"
        )
        subtitle.setStyleSheet("color: #94a3b8;")

        layout.addWidget(heading)
        layout.addWidget(subtitle)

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

        actions_heading = QLabel("Quick Actions")
        actions_heading.setStyleSheet("""
            color: white;
            font-size: 20px;
            font-weight: bold;
        """)

        layout.addWidget(actions_heading)

        scan_button = QPushButton("Scan Screenshot Folder")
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

        scan_button.clicked.connect(self.start_scan)

        gallery_button.clicked.connect(
            lambda: self.pages.setCurrentIndex(1)
        )

        activity_heading = QLabel("Recent Activity")
        activity_heading.setStyleSheet("""
            color: white;
            font-size: 20px;
            font-weight: bold;
        """)

        activity = QLabel("No recent activity yet.")
        activity.setStyleSheet("color: #94a3b8;")

        layout.addWidget(activity_heading)
        layout.addWidget(activity)
        layout.addStretch()

        return page

    # PLACEHOLDER PAGES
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

        description.setStyleSheet(
            "color: #94a3b8; font-size: 14px;"
        )

        layout.addWidget(heading)
        layout.addWidget(description)
        layout.addStretch()

        return page

    # GALLERY
    def create_gallery(self):

        page = QWidget()
        layout = QVBoxLayout(page)

        heading = QLabel("Screenshot Gallery")
        heading.setStyleSheet("""
            color: white;
            font-size: 28px;
            font-weight: bold;
        """)

        subtitle = QLabel(
            "Browse your scanned screenshots."
        )
        subtitle.setStyleSheet(
            "color: #94a3b8; font-size: 14px;"
        )

        layout.addWidget(heading)
        layout.addWidget(subtitle)

        self.gallery_scroll = QScrollArea()
        self.gallery_scroll.setWidgetResizable(True)
        self.gallery_scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: transparent;
            }
        """)

        self.gallery_container = QWidget()

        self.gallery_layout = QGridLayout(
            self.gallery_container
        )

        self.gallery_layout.setSpacing(15)
        self.gallery_layout.setAlignment(
            Qt.AlignmentFlag.AlignTop
        )

        self.gallery_scroll.setWidget(
            self.gallery_container
        )

        layout.addWidget(self.gallery_scroll)

        self.refresh_gallery()

        return page

    def refresh_gallery(self):

        # Remove previous thumbnails
        while self.gallery_layout.count():

            item = self.gallery_layout.takeAt(0)

            if item.widget():
                item.widget().deleteLater()

        if not self.scanned_images:

            empty_label = QLabel(
                "No screenshots found.\n"
                "Go to Dashboard and scan a folder first."
            )

            empty_label.setStyleSheet("""
                color: #94a3b8;
                font-size: 16px;
                padding: 30px;
            """)

            self.gallery_layout.addWidget(empty_label, 0, 0)

            return

        for index, image_path in enumerate(self.scanned_images):

            card = QFrame()
            card.setFixedSize(190, 185)

            card.setStyleSheet("""
                QFrame {
                    background-color: #1c2431;
                    border-radius: 10px;
                }
            """)

            card_layout = QVBoxLayout(card)

            pixmap = QPixmap(str(image_path))

            thumbnail = QPushButton()
            thumbnail.setFixedSize(160, 125)
            thumbnail.setIcon(QIcon(pixmap))
            thumbnail.setIconSize(QSize(150, 115))
            thumbnail.setCursor(
                Qt.CursorShape.PointingHandCursor
            )

            thumbnail.setStyleSheet("""
                QPushButton {
                    background-color: #293244;
                    border: none;
                    border-radius: 6px;
                }
            """)

            thumbnail.clicked.connect(
                lambda checked=False, path=image_path:
                self.open_preview(path)
            )

            filename = QLabel(image_path.name)
            filename.setStyleSheet("""
                color: white;
                font-size: 12px;
            """)

            filename.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            filename.setWordWrap(True)

            card_layout.addWidget(thumbnail)
            card_layout.addWidget(filename)

            self.gallery_layout.addWidget(
                card,
                index // 4,
                index % 4
            )

    # IMAGE PREVIEW
    def open_preview(self, image_path):

        dialog = QDialog(self)
        dialog.setWindowTitle(image_path.name)
        dialog.resize(850, 650)

        layout = QVBoxLayout(dialog)

        image_label = QLabel()

        pixmap = QPixmap(str(image_path))

        image_label.setPixmap(
            pixmap.scaled(
                800,
                550,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
        )

        image_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )
        

        layout.addWidget(image_label)

        dialog.exec()

    # FOLDER SCANNER
    def start_scan(self):

        folder = QFileDialog.getExistingDirectory(
            self,
            "Select Screenshot Folder"
        )

        if not folder:
            return

        self.statusBar().showMessage("Scanning folder...")

        self.scanned_images = scan_folder(folder)
        self.show_duplicates()

        self.refresh_gallery()

        self.statusBar().showMessage(
            f"Scan complete | {len(self.scanned_images)} images found"
        )

        QMessageBox.information(
            self,
            "Scan Complete",
            f"Images found: {len(self.scanned_images)}"
        )


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())