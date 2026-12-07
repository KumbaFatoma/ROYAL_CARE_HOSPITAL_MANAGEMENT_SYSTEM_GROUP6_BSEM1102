from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QGridLayout,
    QScrollArea,
    QFrame,
    QHBoxLayout,
    QSizePolicy
)
from PyQt6.QtCore import Qt, pyqtSignal


class DepartmentWindow(QMainWindow):
    """Department selection window for Royal Care Hospital."""

    department_selected = pyqtSignal(str)
    back_requested = pyqtSignal()

    def __init__(self):
        super().__init__()

        self.setWindowTitle("ROYAL CARE | Department Selection")
        self.setMinimumSize(1100, 700)
        self.resize(1350, 850)

        self.setup_ui()

    def confirm_department(self, department):
        self.department_selected.emit(department)

    def setup_ui(self):
        central_widget = QWidget()
        central_widget.setObjectName("departmentBackground")
        central_widget.setStyleSheet("""
            QWidget#departmentBackground {
                background-color: #F2F7F3;
            }
        """)

        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(55, 30, 55, 25)
        main_layout.setSpacing(15)

        # Header
        header = QHBoxLayout()

        brand = QLabel("ROYAL CARE")
        brand.setStyleSheet("""
            color: #145C3A;
            font-size: 19px;
            font-weight: 900;
            letter-spacing: 3px;
        """)

        brand_subtitle = QLabel("HOSPITAL MANAGEMENT SYSTEM")
        brand_subtitle.setStyleSheet("""
            color: #82958A;
            font-size: 10px;
            font-weight: bold;
            letter-spacing: 2px;
        """)

        header.addWidget(brand)
        header.addStretch()
        header.addWidget(brand_subtitle)

        main_layout.addLayout(header)

        # Main content card
        content_card = QFrame()
        content_card.setObjectName("departmentCard")
        content_card.setStyleSheet("""
            QFrame#departmentCard {
                background-color: white;
                border: 1px solid #E1EBE3;
                border-radius: 20px;
            }
        """)

        card_layout = QVBoxLayout(content_card)
        card_layout.setContentsMargins(35, 25, 35, 25)
        card_layout.setSpacing(12)

        emblem = QLabel("✦")
        emblem.setAlignment(Qt.AlignmentFlag.AlignCenter)
        emblem.setStyleSheet("""
            color: #C5A45B;
            font-size: 27px;
        """)

        title = QLabel("SELECT YOUR DEPARTMENT")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            color: #145C3A;
            font-size: 27px;
            font-weight: 900;
            letter-spacing: 2px;
        """)

        subtitle = QLabel(
            "Choose the department assigned to your staff account."
        )
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("""
            color: #82958A;
            font-size: 13px;
        """)

        accent = QFrame()
        accent.setFixedSize(75, 3)
        accent.setStyleSheet("""
            background-color: #C5A45B;
            border: none;
        """)

        card_layout.addWidget(emblem)
        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)
        card_layout.addWidget(
            accent,
            alignment=Qt.AlignmentFlag.AlignCenter
        )
        card_layout.addSpacing(8)

        departments = [
            "General Medicine",
            "Paediatrics",
            "Surgery",
            "Obstetrics and Gynaecology",
            "Cardiology",
            "Neurology",
            "Dermatology",
            "Orthopaedics",
            "Emergency Medicine",
            "Laboratory",
            "Pharmacy",
            "Radiology",
            "Dentistry",
            "Ophthalmology",
            "Psychiatry",
            "Urology",
            "Oncology",
            "ENT",
            "Nutrition and Dietetics",
            "Physiotherapy",
            "Nursing",
            "Reception",
            "Finance and Billing"
        ]

        # Department grid
        department_container = QWidget()
        department_container.setStyleSheet(
            "background-color: transparent;"
        )

        department_layout = QGridLayout(department_container)
        department_layout.setContentsMargins(5, 5, 5, 5)
        department_layout.setHorizontalSpacing(18)
        department_layout.setVerticalSpacing(14)

        for index, department in enumerate(departments):
            button = QPushButton(department)
            button.setMinimumHeight(58)
            button.setSizePolicy(
                QSizePolicy.Policy.Expanding,
                QSizePolicy.Policy.Fixed
            )
            button.setCursor(Qt.CursorShape.PointingHandCursor)

            button.setStyleSheet("""
                QPushButton {
                    background-color: #F5F9F6;
                    color: #176B45;
                    border: 1px solid #DCE9DF;
                    border-left: 4px solid #176B45;
                    border-radius: 9px;
                    padding: 10px;
                    font-size: 13px;
                    font-weight: bold;
                    text-align: center;
                }

                QPushButton:hover {
                    background-color: #176B45;
                    color: white;
                    border: 1px solid #176B45;
                    border-left: 4px solid #C5A45B;
                }

                QPushButton:pressed {
                    background-color: #105536;
                }
            """)

            button.clicked.connect(
                lambda checked=False, name=department:
                self.confirm_department(name)
            )

            row = index // 3
            column = index % 3

            department_layout.addWidget(
                button,
                row,
                column
            )

        department_layout.setColumnStretch(0, 1)
        department_layout.setColumnStretch(1, 1)
        department_layout.setColumnStretch(2, 1)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setWidget(department_container)
        scroll_area.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll_area.setStyleSheet("""
            QScrollArea {
                background-color: transparent;
                border: none;
            }

            QScrollBar:vertical {
                background-color: #F1F5F1;
                width: 9px;
                border-radius: 4px;
            }

            QScrollBar::handle:vertical {
                background-color: #A9C5B0;
                border-radius: 4px;
                min-height: 30px;
            }

            QScrollBar::handle:vertical:hover {
                background-color: #176B45;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)

        card_layout.addWidget(scroll_area, stretch=1)

        # Back button
        bottom_layout = QHBoxLayout()

        back_button = QPushButton("←  BACK TO WELCOME")
        back_button.setFixedSize(210, 46)
        back_button.setCursor(Qt.CursorShape.PointingHandCursor)

        back_button.setStyleSheet("""
            QPushButton {
                background-color: #F1F6F2;
                color: #176B45;
                border: 1px solid #D7E5DA;
                border-radius: 9px;
                font-size: 12px;
                font-weight: bold;
                letter-spacing: 1px;
            }

            QPushButton:hover {
                background-color: #176B45;
                color: white;
            }
        """)

        back_button.clicked.connect(self.back_requested.emit)

        bottom_layout.addWidget(back_button)
        bottom_layout.addStretch()

        card_layout.addLayout(bottom_layout)

        main_layout.addWidget(
            content_card,
            stretch=1
        )

        # Footer
        footer = QLabel("ROYAL CARE HOSPITAL  • CARE • TRUST • EXCELLENCE")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer.setStyleSheet("""
            color: #82958A;
            font-size: 10px;
            font-weight: bold;
            letter-spacing: 1px;
        """)

        main_layout.addWidget(footer)