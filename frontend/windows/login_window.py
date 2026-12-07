import traceback

from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QMessageBox,
    QSizePolicy
)
from PyQt6.QtCore import Qt, pyqtSignal

from backend.services.login_service import LoginService


class LoginWindow(QMainWindow):
    """Staff login window for Royal Care Hospital."""

    back_requested = pyqtSignal()
    login_successful = pyqtSignal(dict, list, list)

    def __init__(self, department, database_connection):
        super().__init__()

        self.department = department
        self.database_connection = database_connection

        self.database_connection.connect()

        self.login_service = LoginService(
            self.database_connection
        )

        self.setWindowTitle("ROYAL CARE | Staff Login")
        self.setMinimumSize(1100, 700)
        self.resize(1350, 850)

        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        central_widget.setObjectName("loginBackground")
        central_widget.setStyleSheet("""
            QWidget#loginBackground {
                background-color: #F2F7F3;
            }
        """)

        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(60, 30, 60, 25)
        main_layout.setSpacing(0)

        # Header
        header = QHBoxLayout()

        brand = QLabel("ROYAL CARE")
        brand.setStyleSheet("""
            color: #145C3A;
            font-size: 19px;
            font-weight: 900;
            letter-spacing: 3px;
        """)

        brand_tag = QLabel("HOSPITAL MANAGEMENT SYSTEM")
        brand_tag.setStyleSheet("""
            color: #82958A;
            font-size: 10px;
            font-weight: bold;
            letter-spacing: 2px;
        """)

        header.addWidget(brand)
        header.addStretch()
        header.addWidget(brand_tag)

        main_layout.addLayout(header)
        main_layout.addStretch(1)

        # Login card
        login_card = QFrame()
        login_card.setObjectName("staffLoginCard")
        login_card.setMaximumWidth(560)
        login_card.setMinimumWidth(450)

        login_card.setStyleSheet("""
            QFrame#staffLoginCard {
                background-color: white;
                border: 1px solid #E1EBE3;
                border-radius: 22px;
            }
        """)

        card_layout = QVBoxLayout(login_card)
        card_layout.setContentsMargins(55, 40, 55, 40)
        card_layout.setSpacing(13)

        emblem = QLabel("✦")
        emblem.setAlignment(Qt.AlignmentFlag.AlignCenter)
        emblem.setStyleSheet("""
            color: #C5A45B;
            font-size: 32px;
        """)

        title = QLabel("STAFF PORTAL")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            color: #145C3A;
            font-size: 27px;
            font-weight: 900;
            letter-spacing: 3px;
        """)

        subtitle = QLabel("SECURE STAFF AUTHENTICATION")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("""
            color: #82958A;
            font-size: 10px;
            font-weight: bold;
            letter-spacing: 2px;
        """)

        department_card = QFrame()
        department_card.setStyleSheet("""
            QFrame {
                background-color: #F0F6F1;
                border: 1px solid #DCE9DF;
                border-radius: 9px;
            }
        """)

        department_layout = QVBoxLayout(department_card)
        department_layout.setContentsMargins(15, 12, 15, 12)
        department_layout.setSpacing(4)

        department_caption = QLabel("SELECTED DEPARTMENT")
        department_caption.setAlignment(Qt.AlignmentFlag.AlignCenter)
        department_caption.setStyleSheet("""
            color: #82958A;
            font-size: 9px;
            font-weight: bold;
            letter-spacing: 2px;
        """)

        department_label = QLabel(self.department.upper())
        department_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        department_label.setWordWrap(True)
        department_label.setStyleSheet("""
            color: #176B45;
            font-size: 16px;
            font-weight: bold;
        """)

        department_layout.addWidget(department_caption)
        department_layout.addWidget(department_label)

        accent = QFrame()
        accent.setFixedSize(65, 3)
        accent.setStyleSheet("""
            background-color: #C5A45B;
            border: none;
        """)

        # Username
        username_label = QLabel("USERNAME")
        username_label.setStyleSheet("""
            color: #344D3D;
            font-size: 11px;
            font-weight: bold;
            letter-spacing: 1px;
        """)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter your username")
        self.username_input.setMinimumHeight(49)
        self.username_input.setClearButtonEnabled(True)

        # Password
        password_label = QLabel("PASSWORD")
        password_label.setStyleSheet("""
            color: #344D3D;
            font-size: 11px;
            font-weight: bold;
            letter-spacing: 1px;
        """)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )
        self.password_input.setMinimumHeight(49)

        input_style = """
            QLineEdit {
                background-color: #FAFCFA;
                color: #263B2E;
                border: 1px solid #D8E5DB;
                border-radius: 9px;
                padding: 10px 14px;
                font-size: 13px;
                selection-background-color: #176B45;
            }

            QLineEdit:focus {
                background-color: white;
                border: 2px solid #176B45;
            }

            QLineEdit::placeholder {
                color: #A2B0A6;
            }
        """

        self.username_input.setStyleSheet(input_style)
        self.password_input.setStyleSheet(input_style)

        # Buttons
        login_button = QPushButton("SIGN IN TO YOUR ACCOUNT")
        login_button.setMinimumHeight(51)
        login_button.setCursor(Qt.CursorShape.PointingHandCursor)
        login_button.setStyleSheet("""
            QPushButton {
                background-color: #176B45;
                color: white;
                border: none;
                border-radius: 9px;
                font-size: 12px;
                font-weight: bold;
                letter-spacing: 1px;
            }

            QPushButton:hover {
                background-color: #105536;
            }

            QPushButton:pressed {
                background-color: #0B4028;
            }
        """)

        back_button = QPushButton("←  BACK TO DEPARTMENTS")
        back_button.setMinimumHeight(43)
        back_button.setCursor(Qt.CursorShape.PointingHandCursor)
        back_button.setStyleSheet("""
            QPushButton {
                background-color: #F1F6F2;
                color: #176B45;
                border: 1px solid #DCE9DF;
                border-radius: 9px;
                font-size: 11px;
                font-weight: bold;
                letter-spacing: 1px;
            }

            QPushButton:hover {
                background-color: #E5F0E7;
                border: 1px solid #176B45;
            }
        """)

        login_button.clicked.connect(self.handle_login)
        back_button.clicked.connect(self.back_requested.emit)

        self.password_input.returnPressed.connect(
            self.handle_login
        )

        # Assemble card
        card_layout.addWidget(emblem)
        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)
        card_layout.addSpacing(10)

        card_layout.addWidget(department_card)
        card_layout.addWidget(
            accent,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        card_layout.addSpacing(8)
        card_layout.addWidget(username_label)
        card_layout.addWidget(self.username_input)
        card_layout.addWidget(password_label)
        card_layout.addWidget(self.password_input)

        card_layout.addSpacing(10)
        card_layout.addWidget(login_button)
        card_layout.addWidget(back_button)

        main_layout.addWidget(
            login_card,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        main_layout.addStretch(1)

        # Footer
        footer = QLabel(
            "ROYAL CARE HOSPITAL  •  CARE • TRUST • EXCELLENCE"
        )
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer.setStyleSheet("""
            color: #82958A;
            font-size: 10px;
            font-weight: bold;
            letter-spacing: 1px;
        """)

        main_layout.addWidget(footer)

    # LOGIN AUTHENTICATION

    def handle_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()

        if not username or not password:
            QMessageBox.warning(
                self,
                "Missing Information",
                "Please enter both username and password."
            )
            return

        try:
            authenticated = self.login_service.login(
                username,
                password
            )

            if not authenticated:
                QMessageBox.warning(
                    self,
                    "Login Failed",
                    "Invalid username or password, or your account "
                    "is inactive."
                )
                return

            if not self.login_service.has_department_access(
                self.department
            ):
                self.login_service.logout()

                QMessageBox.warning(
                    self,
                    "Access Denied",
                    "You do not have permission to access this department."
                )
                return

            self.login_successful.emit(
                self.login_service.get_current_user(),
                self.login_service.get_current_roles(),
                self.login_service.get_current_departments()
            )

        except Exception:
            traceback.print_exc()

            QMessageBox.critical(
                self,
                "Login Error",
                "An error occurred during login. Please try again."
            )