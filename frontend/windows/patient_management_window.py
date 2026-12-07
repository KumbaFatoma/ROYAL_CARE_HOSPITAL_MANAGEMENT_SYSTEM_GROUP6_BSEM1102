from PyQt6.QtCore import Qt, QDate
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QLabel, QVBoxLayout,
    QHBoxLayout, QTableWidget, QTableWidgetItem,
    QPushButton, QHeaderView, QLineEdit, QMessageBox,
    QDialog, QFormLayout, QComboBox, QDateEdit,
    QCheckBox, QAbstractItemView, QFrame
)

from backend.repositories.patient_repository import PatientRepository
from backend.services.patient_service import PatientService


class PatientFormDialog(QDialog):
    """Register and edit patient information."""

    def __init__(self, patient=None, parent=None):
        super().__init__(parent)

        self.patient = patient

        self.setWindowTitle(
            "Edit Patient Information"
            if patient else "Register New Patient"
        )
        self.setMinimumWidth(550)
        self.resize(570, 650)

        self.setStyleSheet("""
            QDialog {
                background-color: #F3F7F4;
                font-family: "Segoe UI";
            }

            QLabel {
                color: #244B37;
                font-size: 12px;
            }

            QLabel#formTitle {
                color: #176B45;
                font-size: 21px;
                font-weight: bold;
            }

            QLabel#formSubtitle {
                color: #78877E;
                font-size: 11px;
            }

            QLineEdit, QComboBox, QDateEdit {
                background-color: white;
                color: #263B30;
                border: 1px solid #D5E3D9;
                border-radius: 7px;
                padding: 9px;
                min-height: 23px;
                font-size: 12px;
            }

            QLineEdit:focus, QComboBox:focus, QDateEdit:focus {
                border: 2px solid #176B45;
            }

            QCheckBox {
                color: #176B45;
                spacing: 8px;
                font-weight: bold;
            }

            QFrame#formCard {
                background-color: white;
                border: 1px solid #E2EBE4;
                border-radius: 12px;
            }

            QPushButton {
                border: none;
                border-radius: 8px;
                padding: 11px 18px;
                font-weight: bold;
                font-size: 11px;
            }

            QPushButton#saveButton {
                background-color: #176B45;
                color: white;
            }

            QPushButton#saveButton:hover {
                background-color: #104D34;
            }

            QPushButton#cancelButton {
                background-color: white;
                color: #176B45;
                border: 1px solid #176B45;
            }

            QPushButton#cancelButton:hover {
                background-color: #EAF3ED;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(22, 20, 22, 20)
        main_layout.setSpacing(13)

        title = QLabel(
            "EDIT PATIENT" if patient else "NEW PATIENT REGISTRATION"
        )
        title.setObjectName("formTitle")

        subtitle = QLabel(
            "Enter the patient's information below."
        )
        subtitle.setObjectName("formSubtitle")

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)

        card = QFrame()
        card.setObjectName("formCard")

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(20, 18, 20, 18)

        form = QFormLayout()
        form.setSpacing(12)
        form.setLabelAlignment(Qt.AlignmentFlag.AlignLeft)

        self.first_name = QLineEdit()
        self.first_name.setPlaceholderText("Enter first name")

        self.last_name = QLineEdit()
        self.last_name.setPlaceholderText("Enter last name")

        self.dob_checkbox = QCheckBox("Date of birth available")

        self.dob = QDateEdit()
        self.dob.setCalendarPopup(True)
        self.dob.setDisplayFormat("yyyy-MM-dd")
        self.dob.setDate(QDate.currentDate())
        self.dob.setEnabled(False)

        self.dob_checkbox.toggled.connect(self.dob.setEnabled)

        self.gender = QComboBox()
        self.gender.addItems([
            "Not specified", "Male", "Female", "Other"
        ])

        self.phone = QLineEdit()
        self.phone.setPlaceholderText("Enter phone number")

        self.email = QLineEdit()
        self.email.setPlaceholderText("Enter email address")

        self.address = QLineEdit()
        self.address.setPlaceholderText("Enter residential address")

        self.emergency_name = QLineEdit()
        self.emergency_name.setPlaceholderText(
            "Emergency contact person's name"
        )

        self.emergency_phone = QLineEdit()
        self.emergency_phone.setPlaceholderText(
            "Emergency contact phone"
        )

        self.blood_group = QComboBox()
        self.blood_group.addItems([
            "Not specified",
            "A+", "A-", "B+", "B-",
            "AB+", "AB-", "O+", "O-"
        ])

        form.addRow("First Name *", self.first_name)
        form.addRow("Last Name *", self.last_name)
        form.addRow("", self.dob_checkbox)
        form.addRow("Date of Birth", self.dob)
        form.addRow("Gender", self.gender)
        form.addRow("Phone Number", self.phone)
        form.addRow("Email", self.email)
        form.addRow("Address", self.address)
        form.addRow("Emergency Contact", self.emergency_name)
        form.addRow("Emergency Phone", self.emergency_phone)
        form.addRow("Blood Group", self.blood_group)

        card_layout.addLayout(form)
        main_layout.addWidget(card, 1)

        buttons = QHBoxLayout()
        buttons.setSpacing(10)

        save_button = QPushButton("SAVE PATIENT")
        save_button.setObjectName("saveButton")
        save_button.setMinimumHeight(43)
        save_button.setCursor(Qt.CursorShape.PointingHandCursor)

        cancel_button = QPushButton("CANCEL")
        cancel_button.setObjectName("cancelButton")
        cancel_button.setMinimumHeight(43)
        cancel_button.setCursor(Qt.CursorShape.PointingHandCursor)

        save_button.clicked.connect(self.validate_form)
        cancel_button.clicked.connect(self.reject)

        buttons.addStretch()
        buttons.addWidget(save_button)
        buttons.addWidget(cancel_button)

        main_layout.addLayout(buttons)

        if patient:
            self.load_patient()

    def load_patient(self):
        patient = self.patient

        self.first_name.setText(patient["first_name"] or "")
        self.last_name.setText(patient["last_name"] or "")

        dob = patient.get("date_of_birth")

        if dob:
            self.dob_checkbox.setChecked(True)
            self.dob.setDate(
                QDate(dob.year, dob.month, dob.day)
            )

        self.gender.setCurrentText(
            patient.get("gender") or "Not specified"
        )

        self.phone.setText(patient.get("phone_number") or "")
        self.email.setText(patient.get("email") or "")
        self.address.setText(
            patient.get("residential_address") or ""
        )

        self.emergency_name.setText(
            patient.get("emergency_contact_name") or ""
        )

        self.emergency_phone.setText(
            patient.get("emergency_contact_phone") or ""
        )

        self.blood_group.setCurrentText(
            patient.get("blood_group") or "Not specified"
        )

    def validate_form(self):
        if not self.first_name.text().strip():
            QMessageBox.warning(
                self, "Validation", "First name is required."
            )
            return

        if not self.last_name.text().strip():
            QMessageBox.warning(
                self, "Validation", "Last name is required."
            )
            return

        email = self.email.text().strip()

        if email and (
            "@" not in email or "." not in email.split("@")[-1]
        ):
            QMessageBox.warning(
                self, "Validation", "Enter a valid email address."
            )
            return

        if (
            self.dob_checkbox.isChecked()
            and self.dob.date() > QDate.currentDate()
        ):
            QMessageBox.warning(
                self,
                "Validation",
                "Date of birth cannot be in the future."
            )
            return

        self.accept()

    def get_data(self):
        return {
            "first_name": self.first_name.text().strip(),
            "last_name": self.last_name.text().strip(),
            "date_of_birth": (
                self.dob.date().toPyDate()
                if self.dob_checkbox.isChecked()
                else None
            ),
            "gender": (
                None if self.gender.currentText() == "Not specified"
                else self.gender.currentText()
            ),
            "phone_number": self.phone.text().strip() or None,
            "email": self.email.text().strip() or None,
            "address": self.address.text().strip() or None,
            "emergency_contact_name": (
                self.emergency_name.text().strip() or None
            ),
            "emergency_contact_phone": (
                self.emergency_phone.text().strip() or None
            ),
            "blood_group": (
                None if self.blood_group.currentText() == "Not specified"
                else self.blood_group.currentText()
            )
        }


class PatientManagementWindow(QMainWindow):
    """Administrator patient management interface."""

    def __init__(self, database_connection, parent=None):
        super().__init__(parent)

        self.database_connection = database_connection

        self.patient_repository = PatientRepository(
            database_connection
        )

        self.patient_service = PatientService(
            self.patient_repository
        )

        self.setWindowTitle(
            "Royal Care Hospital - Patient Management"
        )
        self.setMinimumSize(1100, 700)
        self.resize(1250, 800)

        self.setup_ui()
        self.load_patients()

    def setup_ui(self):
        central = QWidget()
        central.setObjectName("patientManagementCentral")

        central.setStyleSheet("""
            QWidget#patientManagementCentral {
                background-color: #F3F7F4;
                font-family: "Segoe UI";
            }

            QFrame#headerCard {
                background-color: #176B45;
                border-radius: 14px;
            }

            QLabel#pageTitle {
                color: white;
                font-size: 23px;
                font-weight: bold;
                background: transparent;
            }

            QLabel#pageSubtitle {
                color: #DCEDE2;
                font-size: 12px;
                background: transparent;
            }

            QFrame#tableCard {
                background-color: white;
                border: 1px solid #E2EBE4;
                border-radius: 13px;
            }

            QLineEdit#searchInput {
                background-color: white;
                color: #263B30;
                border: 1px solid #D5E3D9;
                border-radius: 8px;
                padding: 11px;
                font-size: 12px;
            }

            QLineEdit#searchInput:focus {
                border: 2px solid #176B45;
            }

            QTableWidget {
                background-color: white;
                alternate-background-color: #F4F8F5;
                color: #263B30;
                border: none;
                gridline-color: #E8EFEA;
                font-size: 11px;
                selection-background-color: #DCEFE3;
                selection-color: #104D34;
            }

            QTableWidget::item {
                padding: 10px;
                border-bottom: 1px solid #EDF1EE;
            }

            QHeaderView::section {
                background-color: #176B45;
                color: white;
                padding: 12px 8px;
                border: none;
                font-weight: bold;
                font-size: 11px;
            }

            QFrame#actionCard {
                background-color: white;
                border: 1px solid #E2EBE4;
                border-radius: 12px;
            }

            QPushButton {
                background-color: #176B45;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 10px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #104D34;
            }

            QPushButton#secondaryButton {
                background-color: white;
                color: #176B45;
                border: 1px solid #176B45;
            }

            QPushButton#secondaryButton:hover {
                background-color: #EAF3ED;
            }

            QPushButton#warningButton {
                background-color: #A56E28;
            }

            QPushButton#warningButton:hover {
                background-color: #86571F;
            }

            QPushButton#dangerButton {
                background-color: #A94D4D;
            }

            QPushButton#dangerButton:hover {
                background-color: #873939;
            }

            QLabel#recordCount {
                color: #52665A;
                font-size: 11px;
                font-weight: bold;
            }

            QLabel#footer {
                color: #89968D;
                font-size: 10px;
            }
        """)

        self.setCentralWidget(central)

        layout = QVBoxLayout(central)
        layout.setContentsMargins(25, 22, 25, 20)
        layout.setSpacing(14)

        # Header
        header_card = QFrame()
        header_card.setObjectName("headerCard")

        header_layout = QVBoxLayout(header_card)
        header_layout.setContentsMargins(24, 18, 24, 18)
        header_layout.setSpacing(5)

        heading = QLabel("PATIENT MANAGEMENT")
        heading.setObjectName("pageTitle")

        subtitle = QLabel(
            "ROYAL CARE HOSPITAL  |  ADMINISTRATOR PORTAL"
        )
        subtitle.setObjectName("pageSubtitle")

        header_layout.addWidget(heading)
        header_layout.addWidget(subtitle)

        layout.addWidget(header_card)

        # Search and record count
        search_layout = QHBoxLayout()
        search_layout.setSpacing(12)

        self.search_input = QLineEdit()
        self.search_input.setObjectName("searchInput")
        self.search_input.setPlaceholderText(
            "Search by patient ID, name, phone or email..."
        )
        self.search_input.setMinimumHeight(43)
        self.search_input.textChanged.connect(
            self.search_patients
        )

        self.record_count = QLabel("0 PATIENTS")
        self.record_count.setObjectName("recordCount")
        self.record_count.setMinimumWidth(110)

        search_layout.addWidget(self.search_input, 1)
        search_layout.addWidget(self.record_count)

        layout.addLayout(search_layout)

        # Patient table
        table_card = QFrame()
        table_card.setObjectName("tableCard")

        table_layout = QVBoxLayout(table_card)
        table_layout.setContentsMargins(12, 12, 12, 12)

        self.table = QTableWidget()
        self.table.setColumnCount(7)

        self.table.setHorizontalHeaderLabels([
            "Patient ID",
            "First Name",
            "Last Name",
            "Phone",
            "Email",
            "Blood Group",
            "Status"
        ])

        self.table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        self.table.setSelectionMode(
            QAbstractItemView.SelectionMode.SingleSelection
        )

        self.table.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.table.setAlternatingRowColors(True)
        self.table.setShowGrid(False)

        self.table.verticalHeader().setVisible(False)
        self.table.verticalHeader().setDefaultSectionSize(43)

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.table.setMinimumHeight(250)

        table_layout.addWidget(self.table)
        layout.addWidget(table_card, 1)

        # Action buttons
        action_card = QFrame()
        action_card.setObjectName("actionCard")

        action_layout = QVBoxLayout(action_card)
        action_layout.setContentsMargins(12, 12, 12, 12)
        action_layout.setSpacing(10)

        first_row = QHBoxLayout()
        second_row = QHBoxLayout()

        self.register_button = self.create_button(
            "+ REGISTER PATIENT",
            self.add_patient
        )

        self.edit_button = self.create_button(
            "EDIT PATIENT",
            self.edit_patient
        )

        self.deactivate_button = self.create_button(
            "DEACTIVATE",
            self.deactivate_patient,
            "dangerButton"
        )

        self.reactivate_button = self.create_button(
            "REACTIVATE",
            self.reactivate_patient,
            "warningButton"
        )

        self.refresh_button = self.create_button(
            "REFRESH",
            self.load_patients,
            "secondaryButton"
        )

        self.close_button = self.create_button(
            "CLOSE",
            self.close,
            "secondaryButton"
        )

        for button in [
            self.register_button,
            self.edit_button,
            self.deactivate_button
        ]:
            first_row.addWidget(button)

        for button in [
            self.reactivate_button,
            self.refresh_button,
            self.close_button
        ]:
            second_row.addWidget(button)

        action_layout.addLayout(first_row)
        action_layout.addLayout(second_row)

        layout.addWidget(action_card)

        # Footer
        footer = QLabel(
            "ROYAL CARE HOSPITAL  |  PATIENT RECORDS MANAGEMENT"
        )
        footer.setObjectName("footer")

        layout.addWidget(footer)

    def create_button(self, text, callback, object_name=None):
        button = QPushButton(text)

        if object_name:
            button.setObjectName(object_name)

        button.setMinimumHeight(42)
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        button.clicked.connect(callback)

        return button

    def load_patients(self):
        try:
            records = self.patient_service.get_all_patients()
            self.display_patients(records)

        except Exception as error:
            QMessageBox.critical(
                self,
                "Database Error",
                f"Unable to load patients.\n\n{error}"
            )

    def display_patients(self, records):
        self.table.setRowCount(0)

        self.record_count.setText(
            f"{len(records)} PATIENT(S)"
        )

        for patient in records:
            row = self.table.rowCount()
            self.table.insertRow(row)

            values = [
                patient["patient_id"],
                patient["first_name"],
                patient["last_name"],
                patient["phone_number"],
                patient["email"],
                patient["blood_group"],
                patient.get("patient_status", "ACTIVE")
            ]

            for column, value in enumerate(values):
                item = QTableWidgetItem(
                    "" if value is None else str(value)
                )

                item.setTextAlignment(
                    Qt.AlignmentFlag.AlignCenter
                )

                self.table.setItem(row, column, item)

    def search_patients(self):
        try:
            search_text = self.search_input.text().strip()

            if search_text:
                records = self.patient_service.search_patients(
                    search_text
                )
            else:
                records = self.patient_service.get_all_patients()

            self.display_patients(records)

        except Exception as error:
            QMessageBox.critical(
                self, "Search Error", str(error)
            )

    def get_selected_patient(self):
        row = self.table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self,
                "No Selection",
                "Please select a patient from the table first."
            )
            return None

        patient_id = int(self.table.item(row, 0).text())

        return self.patient_service.get_patient(patient_id)

    def add_patient(self):
        dialog = PatientFormDialog(parent=self)

        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        try:
            patient_id = self.patient_service.register_patient(
                **dialog.get_data()
            )

            QMessageBox.information(
                self,
                "Success",
                f"Patient registered successfully.\nPatient ID: {patient_id}"
            )

            self.load_patients()

        except Exception as error:
            QMessageBox.critical(
                self, "Registration Error", str(error)
            )

    def edit_patient(self):
        try:
            patient = self.get_selected_patient()

            if not patient:
                return

            dialog = PatientFormDialog(patient, self)

            if dialog.exec() != QDialog.DialogCode.Accepted:
                return

            self.patient_service.update_patient(
                patient["patient_id"],
                **dialog.get_data()
            )

            QMessageBox.information(
                self,
                "Success",
                "Patient information updated successfully."
            )

            self.load_patients()

        except Exception as error:
            QMessageBox.critical(
                self, "Update Error", str(error)
            )

    def deactivate_patient(self):
        try:
            patient = self.get_selected_patient()

            if not patient:
                return

            if patient.get("patient_status") == "INACTIVE":
                QMessageBox.information(
                    self,
                    "Already Inactive",
                    "This patient is already inactive."
                )
                return

            confirm = QMessageBox.question(
                self,
                "Confirm Deactivation",
                f"Deactivate {patient['first_name']} "
                f"{patient['last_name']}?\n\n"
                "Their medical history will be preserved.",
                QMessageBox.StandardButton.Yes |
                QMessageBox.StandardButton.No
            )

            if confirm != QMessageBox.StandardButton.Yes:
                return

            self.patient_service.deactivate_patient(
                patient["patient_id"]
            )

            QMessageBox.information(
                self,
                "Success",
                "Patient deactivated successfully."
            )

            self.load_patients()

        except Exception as error:
            QMessageBox.critical(
                self, "Deactivation Error", str(error)
            )

    def reactivate_patient(self):
        try:
            patient = self.get_selected_patient()

            if not patient:
                return

            if patient.get("patient_status") == "ACTIVE":
                QMessageBox.information(
                    self,
                    "Already Active",
                    "This patient is already active."
                )
                return

            self.patient_service.reactivate_patient(
                patient["patient_id"]
            )

            QMessageBox.information(
                self,
                "Success",
                "Patient reactivated successfully."
            )

            self.load_patients()

        except Exception as error:
            QMessageBox.critical(
                self, "Reactivation Error", str(error)
            )