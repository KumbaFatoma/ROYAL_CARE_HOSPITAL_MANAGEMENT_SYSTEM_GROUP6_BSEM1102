from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QMessageBox,
    QSizePolicy
)
from PyQt6.QtCore import Qt

from frontend.windows.administrator_login_window import AdministratorLoginWindow
from backend.database_connection import DatabaseConnection
from frontend.windows.dashboard_window import DashboardWindow
from frontend.windows.department_window import DepartmentWindow
from frontend.windows.login_window import LoginWindow
from frontend.windows.patient_login_window import PatientLoginWindow


class MainWindow(QMainWindow):
    """Main application window for Royal Care Hospital."""

    def __init__(self):
        super().__init__()

        self.setWindowTitle("ROYAL CARE | Hospital Management System")
        self.setMinimumSize(1100, 700)
        self.resize(1350, 850)

        self.database_connection = DatabaseConnection()

        self.department_window = None
        self.login_window = None
        self.dashboard_window = None
        self.current_login_service = None

        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        central_widget.setObjectName("mainBackground")
        central_widget.setStyleSheet("""
            QWidget#mainBackground {
                background-color: #F2F7F3;
            }
        """)

        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(65, 35, 65, 30)
        main_layout.setSpacing(0)

        # Top brand section
        top_layout = QHBoxLayout()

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

        top_layout.addWidget(brand)
        top_layout.addStretch()
        top_layout.addWidget(brand_tag)

        main_layout.addLayout(top_layout)
        main_layout.addStretch(1)

        # Main welcome card
        card = QFrame()
        card.setObjectName("welcomeCard")
        card.setMaximumWidth(850)
        card.setMinimumWidth(600)
        card.setStyleSheet("""
            QFrame#welcomeCard {
                background-color: #FFFFFF;
                border: 1px solid #E1EBE3;
                border-radius: 22px;
            }
        """)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(65, 48, 65, 48)
        card_layout.setSpacing(15)

        emblem = QLabel("✦")
        emblem.setAlignment(Qt.AlignmentFlag.AlignCenter)
        emblem.setStyleSheet("""
            color: #C5A45B;
            font-size: 35px;
        """)

        title = QLabel("ROYAL CARE")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            color: #145C3A;
            font-size: 37px;
            font-weight: 900;
            letter-spacing: 4px;
        """)

        subtitle = QLabel("HOSPITAL MANAGEMENT SYSTEM")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("""
            color: #82958A;
            font-size: 11px;
            font-weight: bold;
            letter-spacing: 3px;
        """)

        divider = QFrame()
        divider.setFixedHeight(2)
        divider.setMaximumWidth(90)
        divider.setStyleSheet("background-color: #C5A45B; border: none;")

        welcome = QLabel("Welcome to Royal Care")
        welcome.setAlignment(Qt.AlignmentFlag.AlignCenter)
        welcome.setStyleSheet("""
            color: #243B2E;
            font-size: 23px;
            font-weight: bold;
        """)

        description = QLabel(
            "A better experience in hospital care and management.\n"
            "Please select your access portal to continue."
        )
        description.setAlignment(Qt.AlignmentFlag.AlignCenter)
        description.setWordWrap(True)
        description.setStyleSheet("""
            color: #7A8B80;
            font-size: 13px;
            line-height: 1.5;
        """)

        card_layout.addWidget(emblem)
        card_layout.addWidget(title)
        card_layout.addWidget(subtitle)
        card_layout.addSpacing(12)
        card_layout.addWidget(divider, alignment=Qt.AlignmentFlag.AlignCenter)
        card_layout.addSpacing(12)
        card_layout.addWidget(welcome)
        card_layout.addWidget(description)
        card_layout.addSpacing(20)

        # Portal buttons
        staff_button = QPushButton("STAFF PORTAL")
        patient_button = QPushButton("PATIENT PORTAL")
        administrator_button = QPushButton("ADMINISTRATOR PORTAL")

        buttons = [
            staff_button,
            patient_button,
            administrator_button
        ]

        for button in buttons:
            button.setMinimumHeight(54)
            button.setMaximumWidth(420)
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            button.setSizePolicy(
                QSizePolicy.Policy.Expanding,
                QSizePolicy.Policy.Fixed
            )
            button.setStyleSheet("""
                QPushButton {
                    background-color: #176B45;
                    color: white;
                    border: none;
                    border-radius: 10px;
                    font-size: 13px;
                    font-weight: bold;
                    letter-spacing: 1px;
                    padding: 12px;
                }

                QPushButton:hover {
                    background-color: #105536;
                }

                QPushButton:pressed {
                    background-color: #0B4028;
                }
            """)

            card_layout.addWidget(
                button,
                alignment=Qt.AlignmentFlag.AlignCenter
            )

        staff_button.clicked.connect(self.open_department_window)
        patient_button.clicked.connect(self.open_patient_login)
        administrator_button.clicked.connect(
            self.open_administrator_login
        )

        card_layout.addSpacing(12)

        exit_button = QPushButton("EXIT APPLICATION")
        exit_button.setMinimumHeight(43)
        exit_button.setMaximumWidth(420)
        exit_button.setCursor(Qt.CursorShape.PointingHandCursor)
        exit_button.setStyleSheet("""
            QPushButton {
                background-color: #F5F8F5;
                color: #526B5B;
                border: 1px solid #DCE8DE;
                border-radius: 9px;
                font-size: 11px;
                font-weight: bold;
                letter-spacing: 1px;
            }

            QPushButton:hover {
                background-color: #E8F1EA;
                border: 1px solid #176B45;
                color: #145C3A;
            }
        """)
        exit_button.clicked.connect(self.close)

        card_layout.addWidget(
            exit_button,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        main_layout.addWidget(card, alignment=Qt.AlignmentFlag.AlignCenter)
        main_layout.addStretch(1)

        # Footer
        footer = QHBoxLayout()

        footer_left = QLabel("ROYAL CARE HOSPITAL")
        footer_left.setStyleSheet("""
            color: #82958A;
            font-size: 10px;
            font-weight: bold;
            letter-spacing: 1px;
        """)

        footer_right = QLabel("CARE • TRUST • EXCELLENCE")
        footer_right.setStyleSheet("""
            color: #82958A;
            font-size: 10px;
            font-weight: bold;
            letter-spacing: 1px;
        """)

        footer.addWidget(footer_left)
        footer.addStretch()
        footer.addWidget(footer_right)

        main_layout.addLayout(footer)

    # STAFF DEPARTMENT SELECTION

    def open_department_window(self):
        if self.department_window is None:
            self.department_window = DepartmentWindow()

            self.department_window.back_requested.connect(
                self.return_to_main_window
            )

            self.department_window.department_selected.connect(
                self.handle_department_selection
            )

        self.hide()
        self.department_window.show()
        self.department_window.raise_()
        self.department_window.activateWindow()

    def handle_department_selection(self, department):
        self.login_window = LoginWindow(
            department,
            self.database_connection
        )

        self.login_window.back_requested.connect(
            self.return_to_department_window
        )

        self.login_window.login_successful.connect(
            self.open_dashboard
        )

        if self.department_window is not None:
            self.department_window.hide()

        self.login_window.show()
        self.login_window.raise_()
        self.login_window.activateWindow()

    def return_to_department_window(self):
        if self.login_window is not None:
            self.login_window.close()
            self.login_window = None

        if self.department_window is not None:
            self.department_window.show()
            self.department_window.raise_()
            self.department_window.activateWindow()
        else:
            self.open_department_window()

    # PATIENT LOGIN

    def open_patient_login(self):
        self.login_window = PatientLoginWindow(
            self.database_connection
        )

        self.login_window.back_requested.connect(
            self.return_to_main_window
        )

        self.login_window.login_successful.connect(
            self.open_dashboard
        )

        self.hide()
        self.login_window.show()

    # ADMINISTRATOR LOGIN

    def open_administrator_login(self):
        self.login_window = AdministratorLoginWindow(
            self.database_connection
        )

        self.login_window.back_requested.connect(
            self.return_to_main_window
        )

        self.login_window.login_successful.connect(
            self.open_dashboard
        )

        self.hide()
        self.login_window.show()

    # RETURN TO MAIN WINDOW

    def return_to_main_window(self):
        if self.login_window is not None:
            self.login_window.close()
            self.login_window = None

        if self.department_window is not None:
            self.department_window.close()
            self.department_window = None

        self.show()
        self.raise_()
        self.activateWindow()

    # OPEN DASHBOARD

    def open_dashboard(self, user, roles, departments):
        if self.login_window is None:
            QMessageBox.critical(
                self,
                "Login Error",
                "The login window is unavailable."
            )
            return

        self.current_login_service = getattr(
            self.login_window,
            "login_service",
            None
        )

        self.dashboard_window = DashboardWindow(
            user,
            roles,
            departments,
            self.database_connection
        )

        self.dashboard_window.logout_requested.connect(
            self.handle_logout
        )

        self.login_window.close()
        self.login_window = None

        if self.department_window is not None:
            self.department_window.hide()

        self.hide()

        self.dashboard_window.show()
        self.dashboard_window.raise_()
        self.dashboard_window.activateWindow()

    # LOGOUT

    def handle_logout(self):
        logout_error = None

        if self.current_login_service is not None:
            try:
                self.current_login_service.logout()
            except Exception as error:
                logout_error = str(error)

        if self.dashboard_window is not None:
            self.dashboard_window.close()
            self.dashboard_window = None

        self.current_login_service = None

        if self.login_window is not None:
            self.login_window.close()
            self.login_window = None

        if self.department_window is not None:
            self.department_window.show()
            self.department_window.raise_()
            self.department_window.activateWindow()
        else:
            self.show()
            self.raise_()
            self.activateWindow()

        if logout_error:
            QMessageBox.warning(
                self,
                "Logout Warning",
                "You have been returned to the login selection screen, "
                "but the logout audit entry could not be saved.\n\n"
                + logout_error
            )

    # APPLICATION CLOSE

    def closeEvent(self, event):
        try:
            self.database_connection.close()
        except Exception as error:
            print(
                f"Database connection closing error: {error}"
            )

        event.accept()