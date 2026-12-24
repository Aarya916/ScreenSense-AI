from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QMenuBar,
    QMessageBox
)

from PySide6.QtCore import Qt


class MainWindow(QMainWindow):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("ScreenSense AI")

        self.setMinimumSize(1000, 650)

        self.resize(1280, 800)

        self.create_menu()

        self.create_main_content()

        self.statusBar().showMessage("Ready | ScreenSense AI")


    def create_menu(self):

        menu_bar = self.menuBar()

        file_menu = menu_bar.addMenu("File")

        exit_action = file_menu.addAction("Exit")

        exit_action.triggered.connect(self.close)

        help_menu = menu_bar.addMenu("Help")

        about_action = help_menu.addAction("About")

        about_action.triggered.connect(self.show_about)


    def create_main_content(self):

        central_widget = QWidget()

        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)

        layout.setContentsMargins(30, 30, 30, 30)

        layout.setSpacing(20)

        # Application heading

        heading = QLabel("Welcome to ScreenSense AI")

        heading.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
        """)

        # Application description

        description = QLabel(
            "Your intelligent screenshot management workspace."
        )

        description.setStyleSheet("""
            font-size: 14px;
            color: #888888;
        """)

        # Main placeholder

        content = QLabel(
            "Your screenshot gallery will appear here."
        )

        content.setAlignment(Qt.AlignmentFlag.AlignCenter)

        content.setMinimumHeight(400)

        content.setStyleSheet("""
            background-color: #292d35;
            border-radius: 12px;
            font-size: 18px;
            color: #aaaaaa;
        """)

        layout.addWidget(heading)

        layout.addWidget(description)

        layout.addWidget(content, 1)


    def show_about(self):

        QMessageBox.about(
            self,
            "About ScreenSense AI",
            "ScreenSense AI\n\n"
            "An intelligent screenshot management application.\n\n"
            "Version 0.1.0\n"
            "Currently under development."
        )