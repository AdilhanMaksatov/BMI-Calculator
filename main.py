import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel,
    QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout,
    QGridLayout, QMessageBox
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("BMI Calculator")
        self.setFixedSize(520, 420)

        self.init_ui()
        self.apply_styles()

    def init_ui(self):

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        # === TOP CARD ===
        self.card = QWidget()
        card_layout = QGridLayout()
        card_layout.setSpacing(15)

        # Units
        card_layout.addWidget(QLabel("Units"), 0, 0)
        self.unit_label = QLabel("Metric")
        self.unit_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(self.unit_label, 0, 1)

        # Weight
        card_layout.addWidget(QLabel("Weight"), 1, 0)
        self.weight_input = QLineEdit()
        card_layout.addWidget(self.weight_input, 1, 1)
        card_layout.addWidget(QLabel("kg"), 1, 2)

        # Height
        card_layout.addWidget(QLabel("Height"), 2, 0)
        self.height_input = QLineEdit()
        card_layout.addWidget(self.height_input, 2, 1)
        card_layout.addWidget(QLabel("cm"), 2, 2)

        self.card.setLayout(card_layout)

        # === CALCULATE BUTTON ===
        self.calculate_btn = QPushButton("Calculate")
        self.calculate_btn.clicked.connect(self.calculate_bmi)

        # === BMI RESULT BLOCK ===
        self.bmi_block = QWidget()
        bmi_layout = QHBoxLayout()
        bmi_layout.setContentsMargins(0, 0, 0, 0)

        self.bmi_text = QLabel("Your BMI:")
        self.bmi_value = QLabel("0.0")
        self.bmi_value.setAlignment(Qt.AlignmentFlag.AlignCenter)

        bmi_layout.addWidget(self.bmi_text)
        bmi_layout.addWidget(self.bmi_value)

        self.bmi_block.setLayout(bmi_layout)

        # === CATEGORY BAR ===
        self.category_bar = QHBoxLayout()

        self.under = self.create_category("Underweight\n<18.5", "#f5b041")
        self.normal = self.create_category("Normal weight\n18.5 - 25", "#27ae60")
        self.over = self.create_category("Overweight\n25 - 30", "#e67e22")
        self.obese = self.create_category("Obese\n>30", "#c0392b")

        self.category_bar.addWidget(self.under)
        self.category_bar.addWidget(self.normal)
        self.category_bar.addWidget(self.over)
        self.category_bar.addWidget(self.obese)

        # Add to main layout
        main_layout.addWidget(self.card)
        main_layout.addWidget(self.calculate_btn)
        main_layout.addWidget(self.bmi_block)
        main_layout.addLayout(self.category_bar)

        central.setLayout(main_layout)

    def create_category(self, text, color):
        label = QLabel(text)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label.setStyleSheet(f"""
            background-color: {color};
            color: white;
            padding: 10px;
            font-weight: bold;
        """)
        return label

    def calculate_bmi(self):

        try:
            weight = float(self.weight_input.text())
            height_cm = float(self.height_input.text())

            if weight <= 0 or height_cm <= 0:
                raise ValueError

            height_m = height_cm / 100
            bmi = round(weight / (height_m ** 2), 1)

            self.bmi_value.setText(str(bmi))

            # Highlight active category
            self.reset_categories()

            if bmi < 18.5:
                self.highlight(self.under)
            elif bmi < 25:
                self.highlight(self.normal)
            elif bmi < 30:
                self.highlight(self.over)
            else:
                self.highlight(self.obese)

        except:
            QMessageBox.warning(self, "Error", "Please enter valid numbers.")

    def highlight(self, widget):
        widget.setStyleSheet(widget.styleSheet() + "border: 4px solid white;")

    def reset_categories(self):
        for widget in [self.under, self.normal, self.over, self.obese]:
            widget.setStyleSheet(widget.styleSheet().replace("border: 4px solid white;", ""))

    def apply_styles(self):
        self.setStyleSheet("""
            QMainWindow {
                background-color: #dddddd;
            }

            QWidget#card {
                background-color: white;
            }

            QLabel {
                font-size: 14px;
            }

            QLineEdit {
                padding: 6px;
                border: 1px solid #bbb;
                border-radius: 4px;
                background-color: #f0f0f0;
            }

            QPushButton {
                background-color: #2ecc71;
                color: white;
                padding: 10px;
                font-size: 14px;
                border-radius: 5px;
            }

            QPushButton:hover {
                background-color: #27ae60;
            }
        """)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())