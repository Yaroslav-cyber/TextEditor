from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QTextEdit, QFileDialog, QMessageBox,
    QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QToolBar, QWidget, QSizePolicy
)
from PyQt6.QtGui import QAction
from PyQt6.QtCore import Qt, QSize
import sys


class CustomDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Custom Dialog")
        layout = QVBoxLayout()

        self.label = QLabel("Enter your name:")
        self.input = QLineEdit()
        self.button = QPushButton("OK")
        self.button.clicked.connect(self.accept)

        layout.addWidget(self.label)
        layout.addWidget(self.input)
        layout.addWidget(self.button)
        self.setLayout(layout)


class TextEditor(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Text Editor with PyQt6")
        self.setGeometry(100, 100, 800, 600)

        self.text_edit = QTextEdit()
        self.setCentralWidget(self.text_edit)

        self.current_theme = "light"

        self.create_menu()
        self.create_toolbar()

        self.apply_theme("light.qss")  # Светлая по умолчанию

    def create_menu(self):
        menu_bar = self.menuBar()
        file_menu = menu_bar.addMenu("File")
        help_menu = menu_bar.addMenu("Help")

        open_action = QAction("Open", self)
        open_action.triggered.connect(self.open_file)

        save_action = QAction("Save", self)
        save_action.triggered.connect(self.save_file)

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)

        file_menu.addAction(open_action)
        file_menu.addAction(save_action)
        file_menu.addSeparator()
        file_menu.addAction(exit_action)

        about_action = QAction("About", self)
        about_action.triggered.connect(self.show_about_dialog)
        help_menu.addAction(about_action)

    def create_toolbar(self):
        toolbar = QToolBar("Main Toolbar")
        toolbar.setIconSize(QSize(16, 16))
        self.addToolBar(Qt.ToolBarArea.TopToolBarArea, toolbar)

        open_btn = QAction("Open", self)
        open_btn.triggered.connect(self.open_file)
        toolbar.addAction(open_btn)

        save_btn = QAction("Save", self)
        save_btn.triggered.connect(self.save_file)
        toolbar.addAction(save_btn)

        custom_btn = QAction("Custom Dialog", self)
        custom_btn.triggered.connect(self.open_custom_dialog)
        toolbar.addAction(custom_btn)

        # Разделитель
        toolbar.addSeparator()

        # Растягивающий элемент (чтобы кнопка темы была справа)
        spacer = QWidget()
        spacer.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        toolbar.addWidget(spacer)

        # Кнопка переключения темы
        theme_btn = QAction("🌓 Theme", self)
        theme_btn.triggered.connect(self.toggle_theme)
        toolbar.addAction(theme_btn)

    def toggle_theme(self):
        """Переключение темы между светлой и тёмной"""
        if self.current_theme == "light":
            self.current_theme = "dark"
            self.apply_theme("dark.qss")
        else:
            self.current_theme = "light"
            self.apply_theme("light.qss")

    def apply_theme(self, qss_file):
        """Применяет стили из QSS файла"""
        try:
            with open(qss_file, "r", encoding="utf-8") as f:
                self.setStyleSheet(f.read())
        except FileNotFoundError:
            QMessageBox.warning(self, "Error", f"Theme file '{qss_file}' not found!")

    def open_file(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "Open File", "", "Text Files (*.txt)")
        if file_name:
            with open(file_name, "r", encoding="utf-8") as f:
                self.text_edit.setText(f.read())

    def save_file(self):
        file_name, _ = QFileDialog.getSaveFileName(self, "Save File", "", "Text Files (*.txt)")
        if file_name:
            with open(file_name, "w", encoding="utf-8") as f:
                f.write(self.text_edit.toPlainText())

    def show_about_dialog(self):
        QMessageBox.information(self, "About", "Simple PyQt6 Text Editor\nCreated by You :)")

    def open_custom_dialog(self):
        dialog = CustomDialog()
        if dialog.exec():
            name = dialog.input.text()
            QMessageBox.information(self, "Hello!", f"Hello, {name}!")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TextEditor()
    window.show()
    sys.exit(app.exec())