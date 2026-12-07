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
    QMessageBox
)

from PyQt6.QtCore import Qt, pyqtSignal

from backend.services.login_service import LoginService


class AdministratorLoginWindow(QMainWindow):
    """Login window for Royal Care administrators."""

    back_requested = pyqtSignal()
    login_successful = pyqtSignal(dict, list, list)

    def __init__(self, database_connection):
        super().__init__()

        self.database_connection = database_connection
        self.database_connection.connect()

        self.login_service = LoginService(
            self.database_connection
        )

        self.setWindowTitle(
            "Royal Care Hospital - Administrator Login"
        )
        self.setMinimumSize(1100, 700)

        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        central_widget.setObjectName("administratorCentral")

        central_widget.setStyleSheet("""
            QWidget#administratorCentral {
                background-color: #F3F7F4;
                font-family: "Segoe UI";
            }

            QFrame#loginCard {
                background-color: white;
                border: 1px solid #E1EBE4;
                border-radius: 18px;
            }

            QLabel#hospitalTitle {
                color: #176B45;
                font-size: 27px;
                font-weight: bold;
            }

            QLabel#portalTitle {
                color: #244B37;
                font-size: 19px;
                font-weight: bold;
            }

            QLabel#description {
                color: #78877E;
                font-size: 12px;
            }

            QLabel#fieldLabel {
                color: #244B37;
                font-size: 12px;
                font-weight: bold;
            }

            QLineEdit {
                background-color: #FAFCFA;
                color: #263B30;
                border: 1px solid #D5E3D9;
                border-radius: 8px;
                padding: 11px;
                font-size: 13px;
                min-height: 23px;
            }

            QLineEdit:focus {
                border: 2px solid #176B45;
                background-color: white;
            }

            QPushButton#loginButton {
                background-color: #176B45;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 13px;
                font-size: 13px;
                font-weight: bold;
            }

            QPushButton#loginButton:hover {
                background-color: #104D34;
            }

            QPushButton#backButton {
                background-color: white;
                color: #176B45;
                border: 1px solid #176B45;
                border-radius: 8px;
                padding: 11px;
                font-size: 12px;
                font-weight: bold;
            }

            QPushButton#backButton:hover {
                background-color: #EAF3ED;
            }

            QLabel#footer {
                color: #89968D;
                font-size: 10px;
            }

            QLabel#goldAccent {
                color: #C49A45;
                font-size: 24px;
                font-weight: bold;
            }
        """)

        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(25, 25, 25, 20)
        main_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.setSpacing(15)

        card = QFrame()
        card.setObjectName("loginCard")
        card.setMaximumWidth(510)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(48, 38, 48, 35)
        card_layout.setSpacing(13)

        accent = QLabel("✦")
        accent.setObjectName("goldAccent")
        accent.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title = QLabel("ROYAL CARE HOSPITAL")
        title.setObjectName("hospitalTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        subtitle = QLabel("ADMINISTRATOR PORTAL")
        subtitle.setObjectName("portalTitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        description = QLabel(
            "Secure access to hospital administration"
        )
        description.setObjectName("description")
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)

        card_layout.addWidget(accent)
        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)
        card_layout.addWidget(description)
        card_layout.addSpacing(17)

        username_label = QLabel("ADMINISTRATOR USERNAME")
        username_label.setObjectName("fieldLabel")

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText(
            "Enter administrator username"
        )
        self.username_input.setMinimumHeight(45)

        password_label = QLabel("PASSWORD")
        password_label.setObjectName("fieldLabel")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText(
            "Enter your password"
        )
        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )
        self.password_input.setMinimumHeight(45)

        login_button = QPushButton("SIGN IN AS ADMINISTRATOR")
        login_button.setObjectName("loginButton")
        login_button.setMinimumHeight(48)
        login_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        back_button = QPushButton("BACK")
        back_button.setObjectName("backButton")
        back_button.setMinimumHeight(43)
        back_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        login_button.clicked.connect(self.handle_login)
        back_button.clicked.connect(self.back_requested.emit)

        self.password_input.returnPressed.connect(
            self.handle_login
        )

        card_layout.addWidget(username_label)
        card_layout.addWidget(self.username_input)
        card_layout.addWidget(password_label)
        card_layout.addWidget(self.password_input)
        card_layout.addSpacing(10)
        card_layout.addWidget(login_button)
        card_layout.addWidget(back_button)

        main_layout.addWidget(
            card,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        footer = QLabel(
            "ROYAL CARE HOSPITAL MANAGEMENT SYSTEM  |  "
            "SECURE ADMINISTRATOR ACCESS"
        )
        footer.setObjectName("footer")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)

        main_layout.addWidget(footer)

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

            if not self.login_service.has_role("ADMINISTRATOR"):
                self.login_service.logout()

                QMessageBox.warning(
                    self,
                    "Access Denied",
                    "This login is restricted to administrators."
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