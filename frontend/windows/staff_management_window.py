from datetime import date

from PyQt6.QtCore import Qt, QDate
from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLineEdit,
    QComboBox,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QDialog,
    QFormLayout,
    QDateEdit,
    QDoubleSpinBox,
    QGroupBox,
    QMessageBox,
    QFrame
)

from backend.repositories.staff_repository import StaffRepository
from backend.services.staff_service import StaffService


class StaffFormDialog(QDialog):
    """Dialog for registering and editing hospital staff."""

    def __init__(
        self,
        staff_service,
        admin_user_id,
        staff_record=None,
        parent=None
    ):
        super().__init__(parent)

        self.staff_service = staff_service
        self.admin_user_id = admin_user_id
        self.staff_record = staff_record
        self.is_editing = staff_record is not None

        self.roles = self.staff_service.get_available_roles()
        self.departments = (
            self.staff_service.get_available_departments()
        )

        self.setWindowTitle(
            "Edit Staff Member" if self.is_editing
            else "Register New Staff"
        )
        self.setMinimumWidth(560)
        self.setMinimumHeight(650)

        self.setup_ui()

        if self.is_editing:
            self.load_staff_record()

    def setup_ui(self):
        self.setStyleSheet("""
            QDialog {
                background-color: #F2F7F3;
            }

            QLabel {
                color: #34483B;
                font-size: 12px;
            }

            QGroupBox {
                background-color: white;
                border: 1px solid #DCE9DF;
                border-radius: 10px;
                margin-top: 14px;
                padding: 16px 12px 12px 12px;
                font-size: 13px;
                font-weight: bold;
                color: #176B45;
            }

            QGroupBox::title {
                subcontrol-origin: margin;
                left: 14px;
                padding: 0 6px;
                color: #176B45;
            }

            QLineEdit, QComboBox, QDateEdit, QDoubleSpinBox {
                background-color: #FAFCFA;
                border: 1px solid #CFDDD2;
                border-radius: 6px;
                padding: 9px;
                min-height: 20px;
                color: #26392D;
                selection-background-color: #176B45;
            }

            QLineEdit:focus, QComboBox:focus,
            QDateEdit:focus, QDoubleSpinBox:focus {
                border: 2px solid #26845A;
                background-color: white;
            }

            QPushButton {
                background-color: #176B45;
                color: white;
                font-weight: bold;
                border: none;
                border-radius: 7px;
                padding: 11px 18px;
                min-height: 20px;
            }

            QPushButton:hover {
                background-color: #105536;
            }

            QScrollBar:vertical {
                background: #EDF3EE;
                width: 9px;
                margin: 0;
            }

            QScrollBar::handle:vertical {
                background: #A9CBB4;
                border-radius: 4px;
                min-height: 25px;
            }
        """)

        self.setMinimumWidth(590)
        self.setMinimumHeight(680)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 22, 25, 22)
        main_layout.setSpacing(13)

        heading = QLabel(
            "EDIT STAFF INFORMATION"
            if self.is_editing
            else "NEW STAFF REGISTRATION"
        )
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet("""
            font-size: 21px;
            font-weight: bold;
            color: #176B45;
            padding: 7px;
        """)
        main_layout.addWidget(heading)

        subtitle = QLabel(
            "Update staff details and employment information"
            if self.is_editing
            else "Create a staff profile and hospital login account"
        )
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("""
            color: #718176;
            font-size: 12px;
            padding-bottom: 5px;
        """)
        main_layout.addWidget(subtitle)

        account_group = QGroupBox("LOGIN ACCOUNT")
        account_form = QFormLayout(account_group)
        account_form.setSpacing(10)
        account_form.setLabelAlignment(
            Qt.AlignmentFlag.AlignLeft
        )

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText(
            "Enter a unique username"
        )

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText(
            "Minimum 8 characters"
        )
        self.password_input.setEchoMode(
            QLineEdit.EchoMode.Password
        )

        account_form.addRow("Username:", self.username_input)

        if not self.is_editing:
            account_form.addRow("Password:", self.password_input)

        if self.is_editing:
            self.username_input.setReadOnly(True)

        main_layout.addWidget(account_group)

        personal_group = QGroupBox("PERSONAL INFORMATION")
        personal_form = QFormLayout(personal_group)
        personal_form.setSpacing(9)

        self.first_name_input = QLineEdit()
        self.first_name_input.setPlaceholderText("First name")

        self.last_name_input = QLineEdit()
        self.last_name_input.setPlaceholderText("Last name")

        self.gender_combo = QComboBox()
        self.gender_combo.addItems([
            "Not specified",
            "MALE",
            "FEMALE",
            "OTHER"
        ])

        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Phone number")

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email address")

        self.hire_date_input = QDateEdit()
        self.hire_date_input.setCalendarPopup(True)
        self.hire_date_input.setDisplayFormat("yyyy-MM-dd")
        self.hire_date_input.setDate(QDate.currentDate())
        self.hire_date_input.setMaximumDate(QDate.currentDate())

        personal_form.addRow("First Name *:", self.first_name_input)
        personal_form.addRow("Last Name *:", self.last_name_input)
        personal_form.addRow("Gender:", self.gender_combo)
        personal_form.addRow("Phone:", self.phone_input)
        personal_form.addRow("Email:", self.email_input)
        personal_form.addRow("Hire Date *:", self.hire_date_input)

        main_layout.addWidget(personal_group)

        assignment_group = QGroupBox("ROLE AND DEPARTMENT")
        assignment_form = QFormLayout(assignment_group)
        assignment_form.setSpacing(9)

        self.role_combo = QComboBox()

        for role in self.roles:
            self.role_combo.addItem(
                role["role_name"],
                role["role_name"]
            )

        self.department_combo = QComboBox()

        for department in self.departments:
            self.department_combo.addItem(
                department["department_name"],
                department["department_name"]
            )

        assignment_form.addRow("Staff Role *:", self.role_combo)
        assignment_form.addRow(
            "Department *:",
            self.department_combo
        )

        main_layout.addWidget(assignment_group)

        self.doctor_group = QGroupBox("DOCTOR INFORMATION")
        doctor_form = QFormLayout(self.doctor_group)
        doctor_form.setSpacing(9)

        self.license_input = QLineEdit()
        self.license_input.setPlaceholderText("Medical licence number")

        self.specialization_input = QLineEdit()
        self.specialization_input.setPlaceholderText(
            "e.g. General Medicine, Cardiology"
        )

        self.consultation_fee_input = QDoubleSpinBox()
        self.consultation_fee_input.setRange(0, 100000000)
        self.consultation_fee_input.setDecimals(2)
        self.consultation_fee_input.setPrefix("Le ")
        self.consultation_fee_input.setValue(0)

        doctor_form.addRow("Licence Number *:", self.license_input)
        doctor_form.addRow(
            "Specialization *:",
            self.specialization_input
        )
        doctor_form.addRow(
            "Consultation Fee *:",
            self.consultation_fee_input
        )

        main_layout.addWidget(self.doctor_group)

        self.status_combo = QComboBox()
        self.status_combo.addItems([
            "ACTIVE",
            "INACTIVE",
            "ON_LEAVE",
            "TERMINATED"
        ])

        if self.is_editing:
            status_group = QGroupBox("EMPLOYMENT STATUS")
            status_layout = QFormLayout(status_group)
            status_layout.addRow("Status:", self.status_combo)
            main_layout.addWidget(status_group)

        self.role_combo.currentIndexChanged.connect(
            self.toggle_doctor_fields
        )
        self.toggle_doctor_fields()

        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)

        self.save_button = QPushButton(
            "UPDATE STAFF" if self.is_editing
            else "REGISTER STAFF"
        )

        self.cancel_button = QPushButton("CANCEL")
        self.cancel_button.setStyleSheet("""
            QPushButton {
                background-color: #718176;
                color: white;
                font-weight: bold;
                border: none;
                border-radius: 7px;
                padding: 11px 18px;
            }
            QPushButton:hover {
                background-color: #59685E;
            }
        """)

        self.save_button.clicked.connect(self.save_staff)
        self.cancel_button.clicked.connect(self.reject)

        button_layout.addWidget(self.save_button)
        button_layout.addWidget(self.cancel_button)

        main_layout.addLayout(button_layout)
        
    def toggle_doctor_fields(self):
        is_doctor = (
            self.role_combo.currentData() == "DOCTOR"
        )
        self.doctor_group.setVisible(is_doctor)

    def load_staff_record(self):
        record = self.staff_record

        self.username_input.setText(
            record.get("username") or ""
        )

        self.first_name_input.setText(
            record.get("first_name") or ""
        )

        self.last_name_input.setText(
            record.get("last_name") or ""
        )

        self.phone_input.setText(
            record.get("phone_number") or ""
        )

        self.email_input.setText(
            record.get("email") or ""
        )

        gender = record.get("gender") or "Not specified"
        gender_index = self.gender_combo.findText(
            gender,
            Qt.MatchFlag.MatchFixedString
        )

        if gender_index >= 0:
            self.gender_combo.setCurrentIndex(gender_index)

        hire_date = record.get("hire_date")

        if hire_date:
            self.hire_date_input.setDate(
                QDate(
                    hire_date.year,
                    hire_date.month,
                    hire_date.day
                )
            )

        role_index = self.role_combo.findData(
            record.get("role_name")
        )

        if role_index >= 0:
            self.role_combo.setCurrentIndex(role_index)

        department_index = self.department_combo.findData(
            record.get("department_name")
        )

        if department_index >= 0:
            self.department_combo.setCurrentIndex(
                department_index
            )

        status_index = self.status_combo.findText(
            record.get("employment_status") or "ACTIVE"
        )

        if status_index >= 0:
            self.status_combo.setCurrentIndex(status_index)

        self.license_input.setText(
            record.get("license_number") or ""
        )

        self.specialization_input.setText(
            record.get("specialization") or ""
        )

        fee = record.get("consultation_fee")

        if fee is not None:
            self.consultation_fee_input.setValue(float(fee))

    def save_staff(self):
        try:
            username = self.username_input.text().strip()
            password = self.password_input.text()

            first_name = self.first_name_input.text().strip()
            last_name = self.last_name_input.text().strip()

            gender = self.gender_combo.currentText()

            if gender == "Not specified":
                gender = None

            phone = self.phone_input.text().strip() or None
            email = self.email_input.text().strip() or None

            hire_date = self.hire_date_input.date().toPyDate()

            role_name = self.role_combo.currentData()
            department_name = self.department_combo.currentData()

            is_doctor = role_name == "DOCTOR"

            license_number = (
                self.license_input.text().strip()
                if is_doctor else None
            )

            specialization = (
                self.specialization_input.text().strip()
                if is_doctor else None
            )

            consultation_fee = (
                self.consultation_fee_input.value()
                if is_doctor else None
            )

            if not first_name or not last_name:
                raise ValueError(
                    "First name and last name are required."
                )

            if not username:
                raise ValueError("Username is required.")

            if self.is_editing:
                self.staff_service.update_staff(
                    staff_id=self.staff_record["staff_id"],
                    first_name=first_name,
                    last_name=last_name,
                    gender=gender,
                    phone_number=phone,
                    email=email,
                    hire_date=hire_date,
                    employment_status=self.status_combo.currentText(),
                    role_name=role_name,
                    department_name=department_name,
                    license_number=license_number,
                    specialization=specialization,
                    consultation_fee=consultation_fee
                )

                QMessageBox.information(
                    self,
                    "Staff Updated",
                    "Staff information was updated successfully."
                )

            else:
                if not password:
                    raise ValueError(
                        "A login password is required."
                    )

                result = self.staff_service.register_staff(
                    username=username,
                    password=password,
                    first_name=first_name,
                    last_name=last_name,
                    gender=gender,
                    phone_number=phone,
                    email=email,
                    hire_date=hire_date,
                    role_name=role_name,
                    department_name=department_name,
                    assigned_by=self.admin_user_id,
                    license_number=license_number,
                    specialization=specialization,
                    consultation_fee=consultation_fee
                )

                QMessageBox.information(
                    self,
                    "Staff Registered",
                    "Staff account created successfully.\n\n"
                    f"Staff ID: {result['staff_id']}\n"
                    f"Username: {result['username']}\n\n"
                    "The staff member can now log in using "
                    "the assigned credentials."
                )

            self.accept()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Staff Management Error",
                str(error)
            )


class StaffManagementWindow(QMainWindow):
    """Administrator interface for managing hospital staff."""

    def __init__(self, database_connection, parent=None):
        super().__init__(parent)

        self.database_connection = database_connection
        self.admin_user = getattr(parent, "user", {}) or {}

        self.staff_repository = StaffRepository(
            database_connection
        )

        self.staff_service = StaffService(
            self.staff_repository
        )

        self.setWindowTitle(
            "Royal Care Hospital - Staff Management"
        )

        self.resize(1250, 800)
        self.setMinimumSize(1050, 650)

        self.setup_ui()
        self.load_staff()

    def setup_ui(self):
        central_widget = QWidget()
        central_widget.setStyleSheet("""
            QWidget {
                background-color: #F2F7F3;
                color: #26392D;
                font-family: "Segoe UI";
            }
        """)

        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(25, 22, 25, 22)
        main_layout.setSpacing(15)

        # HEADER
        header_card = QFrame()
        header_card.setStyleSheet("""
            QFrame {
                background-color: #176B45;
                border-radius: 12px;
            }
        """)

        header_layout = QVBoxLayout(header_card)
        header_layout.setContentsMargins(22, 18, 22, 18)
        header_layout.setSpacing(5)

        title = QLabel("ROYAL CARE")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("""
            color: #E9C978;
            font-size: 13px;
            font-weight: bold;
            letter-spacing: 3px;
        """)

        heading = QLabel("STAFF MANAGEMENT")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)
        heading.setStyleSheet("""
            color: white;
            font-size: 25px;
            font-weight: bold;
        """)

        subtitle = QLabel(
            "Register, update and manage hospital staff accounts"
        )
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("""
            color: #E0EEE5;
            font-size: 12px;
        """)

        header_layout.addWidget(title)
        header_layout.addWidget(heading)
        header_layout.addWidget(subtitle)

        main_layout.addWidget(header_card)

        # SEARCH AREA
        search_card = QFrame()
        search_card.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #DCE9DF;
                border-radius: 10px;
            }
        """)

        search_layout = QHBoxLayout(search_card)
        search_layout.setContentsMargins(15, 13, 15, 13)
        search_layout.setSpacing(10)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search by staff ID, name, username or department..."
        )
        self.search_input.setMinimumHeight(42)
        self.search_input.setStyleSheet("""
            QLineEdit {
                background-color: #F8FBF8;
                border: 1px solid #CFDDD2;
                border-radius: 7px;
                padding: 9px 12px;
                color: #26392D;
                font-size: 12px;
            }
            QLineEdit:focus {
                border: 2px solid #26845A;
                background-color: white;
            }
        """)

        search_button = QPushButton("SEARCH")
        refresh_button = QPushButton("REFRESH")

        for button in (search_button, refresh_button):
            button.setMinimumHeight(42)
            button.setMinimumWidth(105)
            button.setStyleSheet("""
                QPushButton {
                    background-color: #176B45;
                    color: white;
                    border: none;
                    border-radius: 7px;
                    padding: 8px 14px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #105536;
                }
            """)

        search_button.clicked.connect(self.search_staff)
        refresh_button.clicked.connect(self.load_staff)

        self.search_input.returnPressed.connect(
            self.search_staff
        )

        search_layout.addWidget(self.search_input, 1)
        search_layout.addWidget(search_button)
        search_layout.addWidget(refresh_button)

        main_layout.addWidget(search_card)

        # TABLE CARD
        table_card = QFrame()
        table_card.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #DCE9DF;
                border-radius: 10px;
            }
        """)

        table_layout = QVBoxLayout(table_card)
        table_layout.setContentsMargins(13, 13, 13, 13)
        table_layout.setSpacing(10)

        table_heading = QLabel("HOSPITAL STAFF DIRECTORY")
        table_heading.setStyleSheet("""
            color: #176B45;
            font-size: 14px;
            font-weight: bold;
            padding: 4px;
        """)

        table_layout.addWidget(table_heading)

        self.staff_table = QTableWidget()
        self.staff_table.setColumnCount(9)

        self.staff_table.setHorizontalHeaderLabels([
            "Staff ID",
            "Username",
            "First Name",
            "Last Name",
            "Role",
            "Department",
            "Phone",
            "Hire Date",
            "Employment Status"
        ])

        self.staff_table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.staff_table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )

        self.staff_table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.staff_table.verticalHeader().setVisible(False)
        self.staff_table.setAlternatingRowColors(True)
        self.staff_table.setShowGrid(False)
        self.staff_table.setMinimumHeight(300)

        header = self.staff_table.horizontalHeader()
        header.setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )
        header.setStretchLastSection(True)

        self.staff_table.verticalHeader().setDefaultSectionSize(38)

        self.staff_table.setStyleSheet("""
            QTableWidget {
                background-color: white;
                alternate-background-color: #F5F9F6;
                border: none;
                gridline-color: #E7EEE9;
                selection-background-color: #DCEFE3;
                selection-color: #176B45;
                font-size: 12px;
            }

            QTableWidget::item {
                padding: 7px;
                border-bottom: 1px solid #E8EFEA;
            }

            QHeaderView::section {
                background-color: #176B45;
                color: white;
                padding: 11px 7px;
                font-weight: bold;
                border: none;
                font-size: 11px;
            }
        """)

        table_layout.addWidget(self.staff_table, 1)
        main_layout.addWidget(table_card, 1)

        # ACTION TOOLBAR
        toolbar = QFrame()
        toolbar.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #DCE9DF;
                border-radius: 10px;
            }
        """)

        toolbar_layout = QGridLayout(toolbar)
        toolbar_layout.setContentsMargins(13, 13, 13, 13)
        toolbar_layout.setSpacing(10)

        self.register_button = QPushButton("+ REGISTER STAFF")
        self.edit_button = QPushButton("EDIT STAFF")
        self.deactivate_button = QPushButton("DEACTIVATE")
        self.reactivate_button = QPushButton("REACTIVATE")
        self.close_button = QPushButton("CLOSE")

        buttons = [
            self.register_button,
            self.edit_button,
            self.deactivate_button,
            self.reactivate_button,
            self.close_button
        ]

        for button in buttons:
            button.setMinimumHeight(43)
            button.setStyleSheet("""
                QPushButton {
                    background-color: #176B45;
                    color: white;
                    font-weight: bold;
                    border: none;
                    border-radius: 7px;
                    padding: 9px 12px;
                    font-size: 11px;
                }

                QPushButton:hover {
                    background-color: #105536;
                }
            """)

        self.deactivate_button.setStyleSheet("""
            QPushButton {
                background-color: #A65A45;
                color: white;
                font-weight: bold;
                border: none;
                border-radius: 7px;
                padding: 9px 12px;
            }
            QPushButton:hover {
                background-color: #87432F;
            }
        """)

        self.reactivate_button.setStyleSheet("""
            QPushButton {
                background-color: #B18A35;
                color: white;
                font-weight: bold;
                border: none;
                border-radius: 7px;
                padding: 9px 12px;
            }
            QPushButton:hover {
                background-color: #92702A;
            }
        """)

        self.register_button.clicked.connect(self.register_staff)
        self.edit_button.clicked.connect(self.edit_staff)
        self.deactivate_button.clicked.connect(self.deactivate_staff)
        self.reactivate_button.clicked.connect(self.reactivate_staff)
        self.close_button.clicked.connect(self.close)

        toolbar_layout.addWidget(self.register_button, 0, 0)
        toolbar_layout.addWidget(self.edit_button, 0, 1)
        toolbar_layout.addWidget(self.deactivate_button, 0, 2)
        toolbar_layout.addWidget(self.reactivate_button, 0, 3)
        toolbar_layout.addWidget(self.close_button, 0, 4)

        main_layout.addWidget(toolbar)

        # FOOTER
        footer = QLabel(
            "ROYAL CARE HOSPITAL MANAGEMENT SYSTEM  |  STAFF ADMINISTRATION"
        )
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer.setStyleSheet("""
            color: #819187;
            font-size: 10px;
            padding: 5px;
        """)

        main_layout.addWidget(footer)

    def load_staff(self):
        try:
            records = self.staff_service.get_all_staff()
            self.display_staff(records)

        except Exception as error:
            QMessageBox.critical(
                self,
                "Loading Error",
                f"Unable to load staff records.\n\n{error}"
            )

    def search_staff(self):
        try:
            search_term = self.search_input.text().strip()

            if not search_term:
                self.load_staff()
                return

            records = self.staff_service.search_staff(
                search_term
            )

            self.display_staff(records)

        except Exception as error:
            QMessageBox.critical(
                self,
                "Search Error",
                str(error)
            )

    def display_staff(self, records):
        self.staff_table.setRowCount(0)

        for record in records:
            row = self.staff_table.rowCount()
            self.staff_table.insertRow(row)

            values = [
                record.get("staff_id"),
                record.get("username"),
                record.get("first_name"),
                record.get("last_name"),
                record.get("role_name") or "Not assigned",
                record.get("department_name") or "Not assigned",
                record.get("phone_number") or "Not recorded",
                record.get("hire_date") or "Not recorded",
                record.get("employment_status")
            ]

            for column, value in enumerate(values):
                item = QTableWidgetItem(str(value or ""))

                item.setTextAlignment(
                    Qt.AlignmentFlag.AlignCenter
                )

                if column == 0:
                    item.setData(
                        Qt.ItemDataRole.UserRole,
                        record["staff_id"]
                    )

                self.staff_table.setItem(
                    row,
                    column,
                    item
                )

    def get_selected_staff(self):
        selected_rows = (
            self.staff_table.selectionModel().selectedRows()
        )

        if not selected_rows:
            QMessageBox.warning(
                self,
                "No Staff Selected",
                "Please select a staff member first."
            )
            return None

        row = selected_rows[0].row()

        item = self.staff_table.item(row, 0)

        staff_id = item.data(
            Qt.ItemDataRole.UserRole
        )

        return self.staff_service.get_staff(int(staff_id))

    def register_staff(self):
        try:
            admin_user_id = self.admin_user.get("user_id")

            if not admin_user_id:
                raise ValueError(
                    "Unable to identify the logged-in administrator."
                )

            dialog = StaffFormDialog(
                self.staff_service,
                admin_user_id,
                parent=self
            )

            if dialog.exec() == QDialog.DialogCode.Accepted:
                self.load_staff()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Registration Error",
                str(error)
            )

    def edit_staff(self):
        try:
            record = self.get_selected_staff()

            if not record:
                return

            dialog = StaffFormDialog(
                self.staff_service,
                self.admin_user.get("user_id"),
                staff_record=record,
                parent=self
            )

            if dialog.exec() == QDialog.DialogCode.Accepted:
                self.load_staff()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Edit Error",
                str(error)
            )

    def deactivate_staff(self):
        record = self.get_selected_staff()

        if not record:
            return

        if record.get("employment_status") in (
            "INACTIVE",
            "TERMINATED"
        ):
            QMessageBox.information(
                self,
                "Already Inactive",
                "This staff member is already inactive."
            )
            return

        answer = QMessageBox.question(
            self,
            "Confirm Deactivation",
            f"Deactivate {record['first_name']} "
            f"{record['last_name']}?\n\n"
            "Their login account will also be disabled.",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        try:
            self.staff_service.deactivate_staff(
                int(record["staff_id"])
            )

            QMessageBox.information(
                self,
                "Staff Deactivated",
                "Staff member and login account deactivated."
            )

            self.load_staff()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Deactivation Error",
                str(error)
            )

    def reactivate_staff(self):
        record = self.get_selected_staff()

        if not record:
            return

        if record.get("employment_status") == "ACTIVE":
            QMessageBox.information(
                self,
                "Already Active",
                "This staff member is already active."
            )
            return

        answer = QMessageBox.question(
            self,
            "Confirm Reactivation",
            f"Reactivate {record['first_name']} "
            f"{record['last_name']}?\n\n"
            "Their login account will also be enabled.",
            QMessageBox.StandardButton.Yes
            | QMessageBox.StandardButton.No
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        try:
            self.staff_service.reactivate_staff(
                int(record["staff_id"])
            )

            QMessageBox.information(
                self,
                "Staff Reactivated",
                "Staff member and login account reactivated."
            )

            self.load_staff()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Reactivation Error",
                str(error)
            )