from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QFrame,
    QScrollArea,
    QMessageBox,
    QSizePolicy
)
from PyQt6.QtCore import Qt, pyqtSignal

from backend.repositories.patient_repository import PatientRepository
from backend.repositories.appointment_repository import AppointmentRepository
from backend.repositories.medical_record_repository import MedicalRecordRepository
from backend.repositories.prescription_repository import PrescriptionRepository
from backend.repositories.invoice_repository import InvoiceRepository

from backend.services.patient_service import PatientService
from backend.services.appointment_service import AppointmentService
from backend.services.medical_record_service import MedicalRecordService
from backend.services.prescription_service import PrescriptionService
from backend.services.invoice_service import InvoiceService

from frontend.windows.patient_profile_window import PatientProfileWindow
from frontend.windows.patient_data_window import PatientDataWindow
from frontend.windows.patient_management_window import PatientManagementWindow
from frontend.windows.staff_module_window import StaffModuleWindow
from frontend.windows.staff_management_window import StaffManagementWindow


class DashboardWindow(QMainWindow):
    """Role-based dashboard for Royal Care Hospital."""

    logout_requested = pyqtSignal()

    COLORS = {
        "emerald": "#176B45",
        "dark_green": "#104D34",
        "green": "#23865A",
        "gold": "#C9A44C",
        "background": "#F3F7F4",
        "white": "#FFFFFF",
        "text": "#263B30",
        "muted": "#78877E",
        "border": "#E2EBE4",
        "light_green": "#E8F2EB"
    }

    FEATURES = {
        "ADMINISTRATOR": [
            "User Management",
            "Department Management",
            "Patient Management",
            "Staff Management",
            "System Settings",
            "Audit Logs",
            "Reports"
        ],
        "DOCTOR": [
            "Patient Records",
            "Appointments",
            "Medical Records",
            "Prescriptions",
            "Laboratory Results"
        ],
        "NURSE": [
            "Patient Records",
            "Patient Monitoring",
            "Admissions"
        ],
        "PATIENT": [
            "My Profile",
            "My Appointments",
            "My Medical Records",
            "My Prescriptions",
            "My Invoices"
        ],
        "RECEPTIONIST": [
            "Patient Registration",
            "Appointment Management",
            "Patient Search"
        ],
        "PHARMACIST": [
            "Medication Inventory",
            "Prescription Dispensing",
            "Stock Management"
        ],
        "ACCOUNTANT": [
            "Invoices",
            "Payments",
            "Financial Reports"
        ],
        "LABORATORY_STAFF": [
            "Laboratory Requests",
            "Test Management",
            "Laboratory Results"
        ]
    }

    PATIENT_FEATURES = {
        "My Profile",
        "My Appointments",
        "My Medical Records",
        "My Prescriptions",
        "My Invoices"
    }

    ADMIN_FEATURES = {
        "Patient Management",
        "Staff Management"
    }

    def __init__(
        self,
        user,
        roles,
        departments,
        database_connection
    ):
        super().__init__()

        self.user = user
        self.roles = roles
        self.departments = departments
        self.database_connection = database_connection

        # Initialise repositories.
        self.patient_repository = PatientRepository(
            database_connection
        )

        self.appointment_repository = AppointmentRepository(
            database_connection
        )

        self.medical_record_repository = MedicalRecordRepository(
            database_connection
        )

        self.prescription_repository = PrescriptionRepository(
            database_connection
        )

        self.invoice_repository = InvoiceRepository(
            database_connection
        )

        # Initialise services.
        self.patient_service = PatientService(
            self.patient_repository
        )

        self.appointment_service = AppointmentService(
            self.appointment_repository
        )

        self.medical_record_service = MedicalRecordService(
            self.medical_record_repository
        )

        self.prescription_service = PrescriptionService(
            self.prescription_repository
        )

        self.invoice_service = InvoiceService(
            self.invoice_repository
        )

        # Keep references to opened windows.
        self.patient_profile_window = None
        self.patient_data_windows = []
        self.staff_module_windows = []
        self.patient_management_windows = []
        self.staff_management_windows = []

        self.setWindowTitle(
            "Royal Care Hospital - Dashboard"
        )

        self.setMinimumSize(1100, 700)
        self.resize(1350, 820)

        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        central_widget.setObjectName("dashboardCentral")

        central_widget.setStyleSheet("""
            QWidget#dashboardCentral {
                background-color: #F3F7F4;
                font-family: "Segoe UI";
            }

            QFrame#sidebar {
                background-color: #104D34;
                border: none;
            }

            QFrame#contentPanel {
                background-color: #F3F7F4;
                border: none;
            }

            QFrame#summaryCard {
                background-color: white;
                border: 1px solid #E2EBE4;
                border-radius: 14px;
            }

            QFrame#modulePanel {
                background-color: white;
                border: 1px solid #E2EBE4;
                border-radius: 16px;
            }

            QLabel#brandTitle {
                color: white;
                font-size: 23px;
                font-weight: bold;
            }

            QLabel#brandSubtitle {
                color: #D0E4D7;
                font-size: 10px;
                letter-spacing: 2px;
            }

            QLabel#sidebarHeading {
                color: #C9A44C;
                font-size: 10px;
                font-weight: bold;
                letter-spacing: 2px;
            }

            QLabel#sidebarValue {
                color: white;
                font-size: 13px;
                font-weight: bold;
            }

            QLabel#sidebarDetails {
                color: #D0E4D7;
                font-size: 11px;
            }

            QLabel#pageHeading {
                color: #176B45;
                font-size: 27px;
                font-weight: bold;
            }

            QLabel#pageSubtitle {
                color: #78877E;
                font-size: 12px;
            }

            QLabel#sectionHeading {
                color: #176B45;
                font-size: 18px;
                font-weight: bold;
            }

            QLabel#summaryValue {
                color: #176B45;
                font-size: 25px;
                font-weight: bold;
            }

            QLabel#summaryLabel {
                color: #78877E;
                font-size: 11px;
                font-weight: bold;
            }

            QPushButton#moduleButton {
                background-color: white;
                color: #176B45;
                border: 1px solid #DCE8DF;
                border-left: 5px solid #C9A44C;
                border-radius: 11px;
                padding: 16px;
                text-align: left;
                font-size: 14px;
                font-weight: bold;
            }

            QPushButton#moduleButton:hover {
                background-color: #E8F2EB;
                border: 1px solid #176B45;
                border-left: 5px solid #C9A44C;
            }

            QPushButton#moduleButton:disabled {
                color: #A4B1A8;
                background-color: #F5F7F5;
                border: 1px solid #E6ECE7;
                border-left: 5px solid #D8DFD9;
            }

            QPushButton#logoutButton {
                background-color: #C9A44C;
                color: #104D34;
                border: none;
                border-radius: 9px;
                padding: 13px;
                font-size: 13px;
                font-weight: bold;
            }

            QPushButton#logoutButton:hover {
                background-color: #DDBD70;
            }

            QScrollArea {
                border: none;
                background: transparent;
            }

            QScrollBar:vertical {
                background: #EAF0EB;
                width: 8px;
                margin: 0;
                border-radius: 4px;
            }

            QScrollBar::handle:vertical {
                background: #A9C6B2;
                min-height: 25px;
                border-radius: 4px;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0;
            }
        """)

        self.setCentralWidget(central_widget)

        root_layout = QHBoxLayout(central_widget)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # --------------------------------------------------
        # LEFT SIDEBAR
        # --------------------------------------------------

        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(255)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(24, 32, 24, 25)
        sidebar_layout.setSpacing(12)

        brand = QLabel("ROYAL CARE")
        brand.setObjectName("brandTitle")

        brand_subtitle = QLabel("HOSPITAL MANAGEMENT")
        brand_subtitle.setObjectName("brandSubtitle")

        sidebar_layout.addWidget(brand)
        sidebar_layout.addWidget(brand_subtitle)

        gold_line = QFrame()
        gold_line.setFixedHeight(3)
        gold_line.setStyleSheet(
            "background-color: #C9A44C; border: none;"
        )

        sidebar_layout.addSpacing(18)
        sidebar_layout.addWidget(gold_line)
        sidebar_layout.addSpacing(28)

        account_heading = QLabel("ACCOUNT INFORMATION")
        account_heading.setObjectName("sidebarHeading")

        sidebar_layout.addWidget(account_heading)

        username = self.user.get("username", "User")

        username_label = QLabel(username)
        username_label.setObjectName("sidebarValue")
        username_label.setWordWrap(True)

        sidebar_layout.addWidget(username_label)

        sidebar_layout.addSpacing(18)

        role_heading = QLabel("ASSIGNED ROLE(S)")
        role_heading.setObjectName("sidebarHeading")

        sidebar_layout.addWidget(role_heading)

        role_label = QLabel(
            ", ".join(self.roles) if self.roles else "Not assigned"
        )
        role_label.setObjectName("sidebarDetails")
        role_label.setWordWrap(True)

        sidebar_layout.addWidget(role_label)

        sidebar_layout.addSpacing(18)

        department_heading = QLabel("DEPARTMENT(S)")
        department_heading.setObjectName("sidebarHeading")

        sidebar_layout.addWidget(department_heading)

        department_label = QLabel(
            ", ".join(self.departments)
            if self.departments
            else "Not applicable"
        )
        department_label.setObjectName("sidebarDetails")
        department_label.setWordWrap(True)

        sidebar_layout.addWidget(department_label)

        sidebar_layout.addStretch()

        system_label = QLabel("ROYAL CARE HOSPITAL")
        system_label.setObjectName("sidebarHeading")
        system_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        sidebar_layout.addWidget(system_label)

        sidebar_footer = QLabel("CARE • COMMITMENT • EXCELLENCE")
        sidebar_footer.setObjectName("sidebarDetails")
        sidebar_footer.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        sidebar_layout.addWidget(sidebar_footer)

        logout_button = QPushButton("LOG OUT")
        logout_button.setObjectName("logoutButton")
        logout_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )
        logout_button.setFixedHeight(46)

        logout_button.clicked.connect(
            self.logout_requested.emit
        )

        sidebar_layout.addSpacing(18)
        sidebar_layout.addWidget(logout_button)

        root_layout.addWidget(sidebar)

        # --------------------------------------------------
        # MAIN CONTENT AREA
        # --------------------------------------------------

        content_panel = QFrame()
        content_panel.setObjectName("contentPanel")

        content_layout = QVBoxLayout(content_panel)
        content_layout.setContentsMargins(35, 30, 35, 25)
        content_layout.setSpacing(20)

        root_layout.addWidget(content_panel, 1)

        # Top header.
        header_layout = QHBoxLayout()

        heading_container = QVBoxLayout()
        heading_container.setSpacing(5)

        page_heading = QLabel("Dashboard")
        page_heading.setObjectName("pageHeading")

        page_subtitle = QLabel(
            "Your Royal Care Hospital workspace"
        )
        page_subtitle.setObjectName("pageSubtitle")

        heading_container.addWidget(page_heading)
        heading_container.addWidget(page_subtitle)

        header_layout.addLayout(heading_container)
        header_layout.addStretch()

        system_status = QLabel("ROYAL CARE SYSTEM")
        system_status.setStyleSheet("""
            background-color: #E8F2EB;
            color: #176B45;
            border: 1px solid #D5E6D9;
            border-radius: 12px;
            padding: 9px 14px;
            font-size: 10px;
            font-weight: bold;
        """)

        header_layout.addWidget(system_status)

        content_layout.addLayout(header_layout)

        # Welcome banner.
        welcome_card = QFrame()
        welcome_card.setStyleSheet("""
            QFrame {
                background-color: #176B45;
                border-radius: 16px;
            }
        """)

        welcome_layout = QVBoxLayout(welcome_card)
        welcome_layout.setContentsMargins(25, 20, 25, 20)
        welcome_layout.setSpacing(7)

        welcome_label = QLabel(
            f"Welcome back, {username}!"
        )
        welcome_label.setStyleSheet("""
            color: white;
            font-size: 22px;
            font-weight: bold;
            background: transparent;
        """)

        welcome_message = QLabel(
            "Manage your hospital activities from one place."
        )
        welcome_message.setStyleSheet("""
            color: #DCEDE2;
            font-size: 12px;
            background: transparent;
        """)

        welcome_layout.addWidget(welcome_label)
        welcome_layout.addWidget(welcome_message)

        content_layout.addWidget(welcome_card)

        # --------------------------------------------------
        # SUMMARY CARDS
        # --------------------------------------------------

        available_features = []

        for role in self.roles:
            available_features.extend(
                self.FEATURES.get(role, [])
            )

        available_features = list(
            dict.fromkeys(available_features)
        )

        summary_layout = QGridLayout()
        summary_layout.setSpacing(14)

        summary_items = [
            ("AVAILABLE MODULES", str(len(available_features))),
            ("ASSIGNED ROLES", str(len(self.roles))),
            ("LINKED DEPARTMENTS", str(len(self.departments)))
        ]

        for index, (label_text, value_text) in enumerate(
            summary_items
        ):
            card = QFrame()
            card.setObjectName("summaryCard")

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(18, 15, 18, 15)
            card_layout.setSpacing(5)

            value_label = QLabel(value_text)
            value_label.setObjectName("summaryValue")

            description_label = QLabel(label_text)
            description_label.setObjectName("summaryLabel")

            card_layout.addWidget(value_label)
            card_layout.addWidget(description_label)

            summary_layout.addWidget(
                card,
                0,
                index
            )

        for column in range(3):
            summary_layout.setColumnStretch(column, 1)

        content_layout.addLayout(summary_layout)

        # --------------------------------------------------
        # MODULE SECTION
        # --------------------------------------------------

        module_header = QHBoxLayout()

        module_title = QLabel("Your Modules")
        module_title.setObjectName("sectionHeading")

        module_description = QLabel(
            "Select a module to continue"
        )
        module_description.setObjectName("pageSubtitle")

        module_header.addWidget(module_title)
        module_header.addStretch()
        module_header.addWidget(module_description)

        content_layout.addLayout(module_header)

        module_panel = QFrame()
        module_panel.setObjectName("modulePanel")

        module_panel_layout = QVBoxLayout(module_panel)
        module_panel_layout.setContentsMargins(
            20, 20, 20, 20
        )

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        module_container = QWidget()

        module_layout = QGridLayout(module_container)
        module_layout.setContentsMargins(5, 5, 5, 5)
        module_layout.setSpacing(15)

        if not available_features:
            empty_label = QLabel(
                "No modules are currently assigned to this account."
            )
            empty_label.setStyleSheet("""
                color: #78877E;
                font-size: 13px;
                padding: 20px;
            """)
            module_layout.addWidget(empty_label, 0, 0)

        for index, feature in enumerate(available_features):

            button = QPushButton(
                f"{feature}\n\nOPEN MODULE  →"
            )

            button.setObjectName("moduleButton")
            button.setMinimumHeight(105)
            button.setSizePolicy(
                QSizePolicy.Policy.Expanding,
                QSizePolicy.Policy.Fixed
            )

            button.setCursor(
                Qt.CursorShape.PointingHandCursor
            )

            is_patient_module = (
                feature in self.PATIENT_FEATURES
                and "PATIENT" in self.roles
            )

            is_admin_patient_module = (
                feature == "Patient Management"
                and "ADMINISTRATOR" in self.roles
            )

            is_admin_staff_module = (
                feature == "Staff Management"
                and "ADMINISTRATOR" in self.roles
            )

            is_staff_module = (
                feature not in self.PATIENT_FEATURES
                and feature not in self.ADMIN_FEATURES
                and any(
                    role != "PATIENT"
                    for role in self.roles
                )
            )

            button.setEnabled(
                is_patient_module
                or is_admin_patient_module
                or is_admin_staff_module
                or is_staff_module
            )

            if is_patient_module:
                button.clicked.connect(
                    lambda checked=False, name=feature:
                    self.open_patient_module(name)
                )

            elif is_admin_patient_module:
                button.clicked.connect(
                    self.open_patient_management
                )

            elif is_admin_staff_module:
                button.clicked.connect(
                    self.open_staff_management
                )

            elif is_staff_module:
                button.clicked.connect(
                    lambda checked=False, name=feature:
                    self.open_staff_module(name)
                )

            module_layout.addWidget(
                button,
                index // 3,
                index % 3
            )

        for column in range(3):
            module_layout.setColumnStretch(column, 1)

        scroll_area.setWidget(module_container)

        module_panel_layout.addWidget(scroll_area)

        content_layout.addWidget(module_panel, 1)

        # Footer.
        footer = QLabel(
            "ROYAL CARE HOSPITAL  |  Excellence in Healthcare"
        )
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer.setStyleSheet("""
            color: #89978E;
            font-size: 10px;
            padding-top: 5px;
        """)

        content_layout.addWidget(footer)

    def get_logged_in_patient_id(self):
        """Find the patient record linked to the logged-in user."""

        user_id = self.user.get("user_id")

        if user_id is None:
            raise ValueError(
                "Unable to identify the logged-in user."
            )

        patient = self.patient_service.get_patient_by_user_id(
            user_id
        )

        if not patient:
            raise ValueError(
                "No patient profile is linked to this account."
            )

        return patient["patient_id"]

    def open_patient_module(self, feature):
        """Open the selected patient dashboard module."""

        try:
            if feature == "My Profile":
                self.open_patient_profile()
                return

            patient_id = self.get_logged_in_patient_id()

            if feature == "My Appointments":
                records = (
                    self.appointment_service
                    .get_appointments_by_patient(patient_id)
                )

                columns = [
                    "Appointment ID",
                    "Date",
                    "Start Time",
                    "End Time",
                    "Doctor",
                    "Department",
                    "Reason",
                    "Status"
                ]

                rows = [
                    [
                        record["appointment_id"],
                        record["appointment_date"],
                        record["start_time"],
                        record["end_time"],
                        record["doctor_name"],
                        record["department_name"],
                        record["reason"],
                        record["appointment_status"]
                    ]
                    for record in records
                ]

            elif feature == "My Medical Records":
                records = (
                    self.medical_record_service
                    .get_medical_records_by_patient(patient_id)
                )

                columns = [
                    "Record ID",
                    "Visit Date",
                    "Doctor",
                    "Chief Complaint",
                    "Symptoms",
                    "Diagnosis",
                    "Treatment Plan",
                    "Status"
                ]

                rows = [
                    [
                        record["medical_record_id"],
                        record["visit_date"],
                        record["doctor_name"],
                        record["chief_complaint"],
                        record["symptoms"],
                        record["diagnosis"],
                        record["treatment_plan"],
                        record["record_status"]
                    ]
                    for record in records
                ]

            elif feature == "My Prescriptions":
                records = (
                    self.prescription_service
                    .get_prescriptions_by_patient(patient_id)
                )

                columns = [
                    "Prescription ID",
                    "Date",
                    "Doctor",
                    "Medication",
                    "Dosage",
                    "Frequency",
                    "Duration",
                    "Quantity",
                    "Instructions",
                    "Status"
                ]

                rows = [
                    (
                        record["prescription_id"],
                        record["prescription_date"],
                        record["doctor_name"] or "Not available",
                        record["medication_name"] or "Not specified",
                        record["dosage"],
                        record["frequency"],
                        record["duration"],
                        record["quantity"],
                        record["instructions"],
                        record["prescription_status"]
                    )
                    for record in records
                ]

            elif feature == "My Invoices":
                records = (
                    self.invoice_service
                    .get_invoices_by_patient(patient_id)
                )

                columns = [
                    "Invoice Number",
                    "Invoice Date",
                    "Due Date",
                    "Total",
                    "Amount Paid",
                    "Balance Due",
                    "Status"
                ]

                rows = [
                    [
                        record["invoice_number"],
                        record["invoice_date"],
                        record["due_date"],
                        record["invoice_total"],
                        record["amount_paid"],
                        record["balance_due"],
                        record["invoice_status"]
                    ]
                    for record in records
                ]

            else:
                return

            window = PatientDataWindow(
                feature,
                columns,
                rows
            )

            self.patient_data_windows.append(window)
            window.show()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Module Error",
                f"Unable to open {feature}.\n\n{error}"
            )

    def open_patient_profile(self):
        """Open the logged-in patient's profile."""

        user_id = self.user.get("user_id")

        if user_id is None:
            QMessageBox.warning(
                self,
                "Account Error",
                "Unable to identify the logged-in patient account."
            )
            return

        self.patient_profile_window = PatientProfileWindow(
            self.patient_service,
            user_id
        )

        self.patient_profile_window.show()

    def open_patient_management(self):
        """Open administrator patient management."""

        if "ADMINISTRATOR" not in self.roles:
            QMessageBox.warning(
                self,
                "Access Denied",
                "Only administrators can manage patient records."
            )
            return

        try:
            window = PatientManagementWindow(
                self.database_connection,
                self
            )

            self.patient_management_windows.append(window)
            window.show()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Patient Management Error",
                f"Unable to open Patient Management.\n\n{error}"
            )

    def open_staff_management(self):
        """Open administrator staff management."""

        if "ADMINISTRATOR" not in self.roles:
            QMessageBox.warning(
                self,
                "Access Denied",
                "Only administrators can manage staff."
            )
            return

        try:
            window = StaffManagementWindow(
                self.database_connection,
                self
            )

            self.staff_management_windows.append(window)
            window.show()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Staff Management Error",
                f"Unable to open Staff Management.\n\n{error}"
            )

    def open_staff_module(self, feature):
        """Open a database-backed staff module."""

        try:
            if feature not in StaffModuleWindow.MODULES:
                QMessageBox.information(
                    self,
                    "Module Not Configured",
                    f"{feature} is listed on the dashboard but "
                    "has not yet been connected to a database screen."
                )
                return

            window = StaffModuleWindow(
                feature,
                self.user,
                self.roles,
                self.database_connection,
                self
            )

            self.staff_module_windows.append(window)
            window.show()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Module Error",
                f"Unable to open {feature}.\n\n{error}"
            )