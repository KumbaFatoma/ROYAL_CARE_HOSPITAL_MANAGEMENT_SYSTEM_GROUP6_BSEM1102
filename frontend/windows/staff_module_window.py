from PyQt6.QtCore import Qt, QDate
from PyQt6.QtWidgets import (
    QCheckBox, QComboBox, QDateEdit, QDialog, QFormLayout,
    QFrame, QHBoxLayout, QLabel, QLineEdit, QMainWindow,
    QMessageBox, QPushButton, QScrollArea, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget
)

from psycopg2.extras import RealDictCursor

from backend.repositories.patient_repository import PatientRepository
from backend.services.patient_service import PatientService


class RecordDetailsDialog(QDialog):
    def __init__(self, title, record, parent=None):
        super().__init__(parent)

        self.setWindowTitle(f"Royal Care Hospital - {title}")
        self.resize(720, 600)

        self.setStyleSheet("""
            QDialog {
                background-color: #F3F7F4;
                font-family: "Segoe UI";
            }

            QLabel#dialogTitle {
                color: #176B45;
                font-size: 21px;
                font-weight: bold;
            }

            QFrame#detailCard {
                background-color: white;
                border: 1px solid #E2EBE4;
                border-radius: 10px;
            }

            QLabel#detailLabel {
                color: #78877E;
                font-size: 11px;
                font-weight: bold;
            }

            QLabel#detailValue {
                color: #244B37;
                font-size: 13px;
            }

            QPushButton {
                background-color: #176B45;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 11px 25px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #104D34;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setSpacing(16)

        heading = QLabel(title.upper())
        heading.setObjectName("dialogTitle")
        layout.addWidget(heading)

        subtitle = QLabel(
            "Complete record information"
        )
        subtitle.setStyleSheet(
            "color:#78877E; font-size:12px;"
        )
        layout.addWidget(subtitle)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet(
            "QScrollArea { border:none; background:transparent; }"
        )

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setSpacing(10)

        for key, value in record.items():

            display_value = (
                str(value)
                if value is not None
                else "Not recorded"
            )

            card = QWidget()
            card.setObjectName("detailCard")

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(15, 12, 15, 12)
            card_layout.setSpacing(5)

            field_label = QLabel(
                key.replace("_", " ").upper()
            )
            field_label.setObjectName("detailLabel")

            field_value = QLabel(display_value)
            field_value.setObjectName("detailValue")
            field_value.setWordWrap(True)
            field_value.setTextInteractionFlags(
                Qt.TextInteractionFlag.TextSelectableByMouse
            )

            card_layout.addWidget(field_label)
            card_layout.addWidget(field_value)

            content_layout.addWidget(card)

        content_layout.addStretch()

        scroll.setWidget(content)
        layout.addWidget(scroll, 1)

        close_button = QPushButton("CLOSE")
        close_button.clicked.connect(self.accept)

        layout.addWidget(
            close_button,
            alignment=Qt.AlignmentFlag.AlignRight
        )

class PatientRegistrationDialog(QDialog):
    """Form for registering a new patient."""

    def __init__(self, patient_service, parent=None):
        super().__init__(parent)

        self.patient_service = patient_service
        self.patient_id = None

        self.setWindowTitle("Register New Patient")
        self.resize(620, 720)

        self.setStyleSheet("""
            QDialog {
                background-color: #F3F7F4;
                font-family: "Segoe UI";
            }

            QLabel {
                color: #244B37;
                font-size: 12px;
            }

            QLineEdit, QComboBox, QDateEdit {
                background-color: white;
                color: #263B30;
                border: 1px solid #D5E3D9;
                border-radius: 7px;
                padding: 9px;
                min-height: 23px;
                selection-background-color: #176B45;
            }

            QLineEdit:focus,
            QComboBox:focus,
            QDateEdit:focus {
                border: 2px solid #176B45;
            }

            QCheckBox {
                color: #176B45;
                spacing: 8px;
            }

            QPushButton {
                background-color: #176B45;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 11px 18px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #104D34;
            }

            QPushButton:disabled {
                background-color: #A7BCAF;
            }
        """)

        self._setup_form()

    def _setup_form(self):
        root = QVBoxLayout(self)

        title = QLabel("PATIENT REGISTRATION")
        title.setStyleSheet(
            "font-size:22px;"
            "font-weight:bold;"
            "color:#176B45;"
            "padding-bottom:5px;"
        )
        root.addWidget(title)

        description = QLabel(
            "Enter the patient's information. "
            "Fields marked with * are required."
        )
        description.setWordWrap(True)
        root.addWidget(description)

        form = QFormLayout()
        form.setVerticalSpacing(12)
        form.setHorizontalSpacing(18)

        self.first_name_input = QLineEdit()
        self.first_name_input.setPlaceholderText("Enter first name")

        self.last_name_input = QLineEdit()
        self.last_name_input.setPlaceholderText("Enter last name")

        self.date_of_birth_checkbox = QCheckBox(
            "Date of birth is available"
        )

        self.date_of_birth_input = QDateEdit()
        self.date_of_birth_input.setCalendarPopup(True)
        self.date_of_birth_input.setDisplayFormat("yyyy-MM-dd")
        self.date_of_birth_input.setDate(QDate.currentDate())
        self.date_of_birth_input.setMaximumDate(QDate.currentDate())
        self.date_of_birth_input.setEnabled(False)

        self.date_of_birth_checkbox.toggled.connect(
            self.date_of_birth_input.setEnabled
        )

        date_container = QWidget()
        date_layout = QVBoxLayout(date_container)
        date_layout.setContentsMargins(0, 0, 0, 0)
        date_layout.addWidget(self.date_of_birth_checkbox)
        date_layout.addWidget(self.date_of_birth_input)

        self.gender_input = QComboBox()
        self.gender_input.addItems([
            "",
            "Female",
            "Male",
            "Other"
        ])

        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText(
            "Enter phone number"
        )

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText(
            "Enter email address"
        )

        self.address_input = QLineEdit()
        self.address_input.setPlaceholderText(
            "Enter residential address"
        )

        self.emergency_name_input = QLineEdit()
        self.emergency_name_input.setPlaceholderText(
            "Emergency contact person's name"
        )

        self.emergency_phone_input = QLineEdit()
        self.emergency_phone_input.setPlaceholderText(
            "Emergency contact phone number"
        )

        self.blood_group_input = QComboBox()
        self.blood_group_input.addItems([
            "",
            "A+",
            "A-",
            "B+",
            "B-",
            "AB+",
            "AB-",
            "O+",
            "O-"
        ])

        form.addRow("First Name *", self.first_name_input)
        form.addRow("Last Name *", self.last_name_input)
        form.addRow("Date of Birth", date_container)
        form.addRow("Gender", self.gender_input)
        form.addRow("Phone Number", self.phone_input)
        form.addRow("Email Address", self.email_input)
        form.addRow("Residential Address", self.address_input)
        form.addRow(
            "Emergency Contact Name",
            self.emergency_name_input
        )
        form.addRow(
            "Emergency Contact Phone",
            self.emergency_phone_input
        )
        form.addRow("Blood Group", self.blood_group_input)

        root.addLayout(form)
        root.addStretch()

        buttons = QHBoxLayout()

        self.save_button = QPushButton("SAVE PATIENT")
        self.save_button.clicked.connect(self.save_patient)

        cancel_button = QPushButton("CANCEL")
        cancel_button.setStyleSheet(
            "background-color:#687B70;"
        )
        cancel_button.clicked.connect(self.reject)

        buttons.addStretch()
        buttons.addWidget(self.save_button)
        buttons.addWidget(cancel_button)

        root.addLayout(buttons)

    def save_patient(self):
        first_name = self.first_name_input.text().strip()
        last_name = self.last_name_input.text().strip()

        email = self.email_input.text().strip() or None

        if not first_name:
            QMessageBox.warning(
                self,
                "Missing Information",
                "Please enter the patient's first name."
            )
            self.first_name_input.setFocus()
            return

        if not last_name:
            QMessageBox.warning(
                self,
                "Missing Information",
                "Please enter the patient's last name."
            )
            self.last_name_input.setFocus()
            return

        if email and (
            "@" not in email
            or "." not in email.split("@")[-1]
        ):
            QMessageBox.warning(
                self,
                "Invalid Email",
                "Please enter a valid email address."
            )
            self.email_input.setFocus()
            return

        date_of_birth = None

        if self.date_of_birth_checkbox.isChecked():
            selected_date = self.date_of_birth_input.date()

            if selected_date > QDate.currentDate():
                QMessageBox.warning(
                    self,
                    "Invalid Date",
                    "Date of birth cannot be in the future."
                )
                return

            date_of_birth = selected_date.toPyDate()

        gender = self.gender_input.currentText() or None
        blood_group = self.blood_group_input.currentText() or None

        try:
            self.save_button.setEnabled(False)
            self.save_button.setText("SAVING...")

            self.patient_id = self.patient_service.register_patient(
                first_name=first_name,
                last_name=last_name,
                date_of_birth=date_of_birth,
                gender=gender,
                phone_number=(
                    self.phone_input.text().strip() or None
                ),
                email=email,
                address=(
                    self.address_input.text().strip() or None
                ),
                emergency_contact_name=(
                    self.emergency_name_input.text().strip() or None
                ),
                emergency_contact_phone=(
                    self.emergency_phone_input.text().strip() or None
                ),
                blood_group=blood_group,
                user_id=None
            )

            QMessageBox.information(
                self,
                "Registration Successful",
                f"Patient registered successfully.\n\n"
                f"Patient ID: {self.patient_id}"
            )

            self.accept()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Registration Failed",
                f"Unable to register the patient.\n\n{error}"
            )

        finally:
            self.save_button.setEnabled(True)
            self.save_button.setText("SAVE PATIENT")


class StaffModuleWindow(QMainWindow):
    """Role-aware, database-backed staff module browser."""

    MODULES = {

        "User Management": (
            "System Users",
            """
            SELECT
                u.user_id,
                u.username,
                u.email,
                u.account_status,
                u.created_at,
                COALESCE(
                    STRING_AGG(DISTINCT r.role_name, ', '), ''
                ) AS roles,
                COALESCE(
                    STRING_AGG(DISTINCT d.department_name, ', '), ''
                ) AS departments
            FROM users u
            LEFT JOIN user_roles ur ON ur.user_id = u.user_id
            LEFT JOIN roles r ON r.role_id = ur.role_id
            LEFT JOIN user_departments ud ON ud.user_id = u.user_id
            LEFT JOIN departments d ON d.department_id = ud.department_id
            GROUP BY u.user_id
            ORDER BY u.user_id
            """,
            "View user accounts and their role/department assignments. "
            "Password hashes are never displayed."
        ),

        "Department Management": (
            "Hospital Departments",
            """
            SELECT
                department_id,
                department_name,
                description,
                location,
                contact_number
            FROM departments
            ORDER BY department_name
            """,
            "Department directory."
        ),

        "System Settings": (
            "System Information",
            """
            SELECT
                current_database() AS database_name,
                current_user AS database_user,
                version() AS postgresql_version,
                CURRENT_TIMESTAMP AS server_time
            """,
            "This database schema has no persistent system_settings "
            "table. This screen shows live database information only."
        ),

        "Audit Logs": (
            "Audit History",
            """
            SELECT
                al.audit_log_id,
                al.action_timestamp,
                u.username,
                al.action,
                al.table_name,
                al.record_id,
                al.action_details,
                al.ip_address
            FROM audit_logs al
            LEFT JOIN users u ON u.user_id = al.user_id
            ORDER BY al.action_timestamp DESC
            LIMIT 500
            """,
            "Latest 500 audit events."
        ),

        "Reports": (
            "Hospital Summary",
            """
            SELECT
                'Registered patients' AS metric,
                COUNT(*)::text AS value
            FROM patients

            UNION ALL

            SELECT 'Staff members', COUNT(*)::text
            FROM staff

            UNION ALL

            SELECT 'Appointments', COUNT(*)::text
            FROM appointments

            UNION ALL

            SELECT 'Active admissions', COUNT(*)::text
            FROM admissions
            WHERE admission_status = 'ADMITTED'

            UNION ALL

            SELECT 'Laboratory requests', COUNT(*)::text
            FROM lab_requests

            UNION ALL

            SELECT 'Prescriptions', COUNT(*)::text
            FROM prescriptions

            UNION ALL

            SELECT 'Invoices', COUNT(*)::text
            FROM invoices

            UNION ALL

            SELECT
                'Outstanding balance',
                COALESCE(
                    TO_CHAR(
                        SUM(balance_due),
                        'FM999,999,990.00'
                    ),
                    '0.00'
                )
            FROM vw_invoice_payment_summary

            ORDER BY metric
            """,
            "Live summary counts and outstanding invoice balance."
        ),

        "Patient Records": (
            "Patient Directory",
            """
            SELECT
                patient_id,
                first_name,
                last_name,
                date_of_birth,
                gender,
                phone_number,
                email,
                blood_group,
                emergency_contact_name,
                emergency_contact_phone,
                registration_date
            FROM patients
            ORDER BY last_name, first_name
            """,
            "Patient demographic and registration records. "
            "Access is limited to authenticated staff roles."
        ),

        "Appointments": (
            "My Clinical Appointments",
            """
            SELECT
                appointment_id,
                appointment_date,
                start_time,
                end_time,
                patient_id,
                patient_name,
                doctor_id,
                doctor_name,
                department_name,
                reason,
                appointment_status
            FROM vw_appointment_details
            WHERE doctor_id = %s
            ORDER BY appointment_date DESC, start_time DESC
            """,
            "Appointments assigned to the logged-in doctor."
        ),

        "Medical Records": (
            "My Medical Records",
            """
            SELECT
                medical_record_id,
                patient_id,
                patient_name,
                visit_date,
                chief_complaint,
                symptoms,
                diagnosis,
                examination_notes,
                treatment_plan,
                doctor_notes,
                record_status
            FROM vw_patient_medical_history
            WHERE doctor_id = %s
            ORDER BY visit_date DESC
            """,
            "Clinical records authored by the logged-in doctor."
        ),

        "Prescriptions": (
            "My Prescriptions",
            """
            SELECT
                prescription_id,
                prescription_date,
                patient_id,
                patient_name,
                medication_name,
                dosage,
                frequency,
                duration,
                quantity,
                instructions,
                prescription_status
            FROM vw_prescription_details
            WHERE doctor_id = %s
            ORDER BY prescription_date DESC
            """,
            "Prescriptions authored by the logged-in doctor."
        ),

        "Laboratory Results": (
            "Laboratory Results",
            """
            SELECT
                lr.lab_request_id,
                lr.patient_id,
                p.first_name || ' ' || p.last_name AS patient_name,
                lt.test_name,
                lri.item_status,
                res.result_value,
                COALESCE(
                    res.result_unit,
                    'Not recorded'
                ) AS result_unit,
                res.reference_range,
                res.interpretation,
                res.result_date,
                res.verification_status
            FROM lab_requests lr
            JOIN patients p
                ON p.patient_id = lr.patient_id
            JOIN lab_request_items lri
                ON lri.lab_request_id = lr.lab_request_id
            JOIN lab_tests lt
                ON lt.lab_test_id = lri.lab_test_id
            LEFT JOIN lab_results res
                ON res.lab_request_item_id = lri.lab_request_item_id
            ORDER BY lr.request_date DESC
            """,
            "Laboratory requests and results. Laboratory staff can "
            "view laboratory results. Doctors see results associated "
            "with their own doctor profile."
        ),

        "Patient Monitoring": (
            "Current Admissions and Rooms",
            """
            SELECT
                a.admission_id,
                a.patient_id,
                p.first_name || ' ' || p.last_name AS patient_name,
                p.phone_number,
                r.room_number,
                r.room_type,
                r.floor_number,
                a.doctor_id,
                a.admission_date,
                a.admission_reason,
                a.admission_status
            FROM admissions a
            JOIN patients p
                ON p.patient_id = a.patient_id
            JOIN rooms r
                ON r.room_id = a.room_id
            WHERE a.admission_status = 'ADMITTED'
            ORDER BY a.admission_date DESC
            """,
            "Current admitted patients, their allocated rooms "
            "and admission information. Vital-sign monitoring "
            "requires a separate observations table."
        ),

        "Admissions": (
            "Patient Admissions",
            """
            SELECT
                a.admission_id,
                a.patient_id,
                p.first_name || ' ' || p.last_name AS patient_name,
                p.phone_number,
                r.room_number,
                r.room_type,
                a.doctor_id,
                a.admission_date,
                a.discharge_date,
                a.admission_reason,
                a.admission_status
            FROM admissions a
            JOIN patients p
                ON p.patient_id = a.patient_id
            JOIN rooms r
                ON r.room_id = a.room_id
            ORDER BY a.admission_date DESC
            """,
            "All patient admissions, including discharged patients."
        ),

        "Nursing Notes": (
            "Nursing Notes",
            None,
            "The supplied database has no nursing_notes table. "
            "A dedicated table and migration are required before "
            "nursing notes can be safely recorded."
        ),

        "Patient Registration": (
            "Registered Patients",
            """
            SELECT
                patient_id,
                first_name,
                last_name,
                date_of_birth,
                gender,
                phone_number,
                email,
                residential_address,
                emergency_contact_name,
                emergency_contact_phone,
                blood_group,
                registration_date
            FROM patients
            ORDER BY patient_id DESC
            """,
            "Register new patients and view existing patient records."
        ),

        "Appointment Management": (
            "Appointment Management",
            """
            SELECT *
            FROM vw_appointment_details
            ORDER BY appointment_date DESC, start_time DESC
            """,
            "All appointment bookings with patient, doctor "
            "and department details."
        ),

        "Patient Search": (
            "Patient Search",
            """
            SELECT
                patient_id,
                first_name,
                last_name,
                date_of_birth,
                gender,
                phone_number,
                email,
                blood_group,
                residential_address
            FROM patients
            ORDER BY last_name, first_name
            """,
            "Use the search field to find patient records."
        ),

        "Medication Inventory": (
            "Medication Inventory",
            """
            SELECT
                medication_id,
                medication_name,
                generic_name,
                medication_category,
                manufacturer,
                dosage_form,
                strength,
                unit_price,
                stock_quantity,
                reorder_level,
                expiry_date,
                medication_status
            FROM medications
            ORDER BY medication_name
            """,
            "Medication catalogue and stock levels."
        ),

        "Prescription Dispensing": (
            "Active Prescriptions",
            """
            SELECT
                prescription_id,
                prescription_date,
                patient_id,
                patient_name,
                doctor_name,
                medication_name,
                dosage,
                frequency,
                duration,
                quantity,
                instructions,
                prescription_status
            FROM vw_prescription_details
            WHERE prescription_status = 'ACTIVE'
            ORDER BY prescription_date DESC
            """,
            "Active prescriptions for pharmacy review. "
            "Dispensing transactions are not separately tracked "
            "in the supplied schema."
        ),

        "Stock Management": (
            "Medication Stock Management",
            """
            SELECT
                medication_id,
                medication_name,
                generic_name,
                medication_category,
                manufacturer,
                dosage_form,
                strength,
                unit_price,
                stock_quantity,
                reorder_level,
                expiry_date,
                CASE
                    WHEN expiry_date IS NOT NULL
                         AND expiry_date < CURRENT_DATE
                        THEN 'EXPIRED'
                    WHEN stock_quantity <= reorder_level
                        THEN 'REORDER'
                    WHEN expiry_date IS NOT NULL
                         AND expiry_date <= CURRENT_DATE
                             + INTERVAL '90 days'
                        THEN 'EXPIRING SOON'
                    ELSE 'IN STOCK'
                END AS stock_alert,
                medication_status
            FROM medications
            ORDER BY medication_name
            """,
            "All medicines with stock quantities, reorder levels "
            "and expiry alerts."
        ),

        "Invoices": (
            "Patient Invoices",
            """
            SELECT
                invoice_id,
                invoice_number,
                patient_id,
                patient_name,
                invoice_date,
                due_date,
                invoice_total,
                amount_paid,
                balance_due,
                invoice_status
            FROM vw_invoice_payment_summary
            ORDER BY invoice_date DESC
            """,
            "Invoice totals and payment balances."
        ),

        "Payments": (
            "Payment Transactions",
            """
            SELECT
                pay.payment_id,
                pay.payment_reference,
                i.invoice_number,
                p.first_name || ' ' || p.last_name AS patient_name,
                pay.payment_amount,
                pay.payment_method,
                pay.payment_date,
                pay.payment_status,
                s.first_name || ' ' || s.last_name AS received_by
            FROM payments pay
            JOIN invoices i
                ON i.invoice_id = pay.invoice_id
            JOIN patients p
                ON p.patient_id = i.patient_id
            JOIN staff s
                ON s.staff_id = pay.received_by
            ORDER BY pay.payment_date DESC
            """,
            "Recorded payment transactions."
        ),

        "Financial Reports": (
            "Financial Summary",
            """
            SELECT
                'Invoice value' AS metric,
                COALESCE(
                    TO_CHAR(
                        SUM(invoice_total),
                        'FM999,999,990.00'
                    ),
                    '0.00'
                ) AS amount
            FROM vw_invoice_payment_summary

            UNION ALL

            SELECT
                'Confirmed payments',
                COALESCE(
                    TO_CHAR(
                        SUM(payment_amount),
                        'FM999,999,990.00'
                    ),
                    '0.00'
                )
            FROM payments
            WHERE payment_status = 'CONFIRMED'

            UNION ALL

            SELECT
                'Outstanding balance',
                COALESCE(
                    TO_CHAR(
                        SUM(balance_due),
                        'FM999,999,990.00'
                    ),
                    '0.00'
                )
            FROM vw_invoice_payment_summary

            UNION ALL

            SELECT
                'Unpaid invoices',
                COUNT(*)::text
            FROM invoices
            WHERE invoice_status = 'UNPAID'

            ORDER BY metric
            """,
            "Summary derived from invoice and payment records."
        ),

        "Laboratory Requests": (
            "Laboratory Requests",
            """
            SELECT *
            FROM vw_laboratory_details
            ORDER BY request_date DESC
            """,
            "Requests, test items and available results."
        ),

        "Test Management": (
            "Laboratory Test Catalogue",
            """
            SELECT
                lab_test_id,
                test_name,
                test_category,
                description,
                test_price,
                normal_range,
                preparation_instructions,
                test_status
            FROM lab_tests
            ORDER BY test_name
            """,
            "Configured laboratory tests."
        ),
    }

    def __init__(
        self,
        feature,
        user,
        roles,
        database_connection,
        parent=None
    ):
        super().__init__(parent)

        if feature not in self.MODULES:
            raise ValueError(
                f"Unknown staff module: {feature}"
            )

        self.feature = feature
        self.user = user or {}
        self.roles = roles or []
        self.database_connection = database_connection

        self.records = []
        self.columns = []

        self.setWindowTitle(
            f"Royal Care Hospital - {feature}"
        )
        self.resize(1180, 720)

        self._setup_ui()
        self.load_records()

    def _setup_ui(self):
        central = QWidget()
        central.setObjectName("staffModuleCentral")

        central.setStyleSheet("""
            QWidget#staffModuleCentral {
                background-color: #F3F7F4;
                font-family: "Segoe UI";
            }

            QFrame#headerCard {
                background-color: #176B45;
                border-radius: 14px;
            }

            QLabel#moduleTitle {
                color: white;
                font-size: 23px;
                font-weight: bold;
                background: transparent;
            }

            QLabel#moduleSubtitle {
                color: #DCEDE2;
                font-size: 12px;
                background: transparent;
            }

            QFrame#tableCard {
                background-color: white;
                border: 1px solid #E2EBE4;
                border-radius: 14px;
            }

            QLineEdit {
                background-color: white;
                color: #263B30;
                border: 1px solid #D5E3D9;
                border-radius: 8px;
                padding: 11px;
                font-size: 12px;
            }

            QLineEdit:focus {
                border: 2px solid #176B45;
            }

            QPushButton {
                background-color: #176B45;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 17px;
                font-size: 11px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #104D34;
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
                padding: 9px;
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

            QScrollBar:horizontal,
            QScrollBar:vertical {
                background: #EDF3EE;
                width: 9px;
                height: 9px;
                border-radius: 4px;
            }

            QScrollBar::handle:horizontal,
            QScrollBar::handle:vertical {
                background: #A9C6B2;
                border-radius: 4px;
                min-width: 25px;
                min-height: 25px;
            }

            QScrollBar::add-line,
            QScrollBar::sub-line {
                width: 0;
                height: 0;
            }
        """)

        root = QVBoxLayout(central)
        root.setContentsMargins(25, 22, 25, 22)
        root.setSpacing(16)

        # Premium module header.
        header = QFrame()
        header.setObjectName("headerCard")

        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(24, 19, 24, 19)
        header_layout.setSpacing(6)

        title = QLabel(
            self.MODULES[self.feature][0]
        )
        title.setObjectName("moduleTitle")

        subtitle = QLabel(
            "ROYAL CARE HOSPITAL  |  "
            + self.feature.upper()
        )
        subtitle.setObjectName("moduleSubtitle")

        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)

        root.addWidget(header)

        # Module description.
        self.description = QLabel(
            self.MODULES[self.feature][2]
        )
        self.description.setWordWrap(True)
        self.description.setStyleSheet("""
            color: #687B70;
            font-size: 12px;
            padding: 3px 2px;
        """)

        root.addWidget(self.description)

        # Search and action controls.
        controls = QHBoxLayout()
        controls.setSpacing(10)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Search records by name, ID or other details..."
        )
        self.search_input.setMinimumHeight(42)

        self.search_input.textChanged.connect(
            self.apply_search
        )

        controls.addWidget(self.search_input, 1)

        if self.feature == "Patient Registration":
            if "RECEPTIONIST" in self._get_role_names():

                register_button = QPushButton(
                    "+ REGISTER PATIENT"
                )
                register_button.setMinimumHeight(42)

                register_button.clicked.connect(
                    self.open_registration_form
                )

                controls.addWidget(register_button)

        refresh = QPushButton("REFRESH")
        refresh.setMinimumHeight(42)

        refresh.clicked.connect(
            self.load_records
        )

        controls.addWidget(refresh)

        root.addLayout(controls)

        # Main records card.
        table_card = QFrame()
        table_card.setObjectName("tableCard")

        table_layout = QVBoxLayout(table_card)
        table_layout.setContentsMargins(12, 12, 12, 12)

        self.table = QTableWidget()

        self.table.setAlternatingRowColors(True)

        self.table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )

        self.table.verticalHeader().setVisible(False)
        self.table.verticalHeader().setDefaultSectionSize(42)

        self.table.horizontalHeader().setStretchLastSection(
            True
        )

        self.table.horizontalHeader().setMinimumSectionSize(
            110
        )

        self.table.setShowGrid(False)

        self.table.cellDoubleClicked.connect(
            self.show_details
        )

        table_layout.addWidget(self.table)
        root.addWidget(table_card, 1)

        # Footer.
        footer_layout = QHBoxLayout()

        footer = QLabel(
            "Double-click any record to view complete details."
        )
        footer.setStyleSheet("""
            color: #78877E;
            font-size: 11px;
        """)

        close = QPushButton("CLOSE")
        close.setMinimumWidth(110)
        close.clicked.connect(self.close)

        footer_layout.addWidget(footer)
        footer_layout.addStretch()
        footer_layout.addWidget(close)

        root.addLayout(footer_layout)

        self.setCentralWidget(central)

    def open_registration_form(self):
        """Open the receptionist patient registration form."""

        if "RECEPTIONIST" not in self._get_role_names():
            QMessageBox.warning(
                self,
                "Access Denied",
                "Only authorized receptionists can register patients."
            )
            return

        try:
            patient_repository = PatientRepository(
                self.database_connection
            )

            patient_service = PatientService(
                patient_repository
            )

            dialog = PatientRegistrationDialog(
                patient_service,
                self
            )

            if dialog.exec() == QDialog.DialogCode.Accepted:
                self.load_records()

        except Exception as error:
            QMessageBox.critical(
                self,
                "Registration Error",
                str(error)
            )

    def _get_role_names(self):
        """Normalize role values from the login service."""

        names = set()

        for role in self.roles:
            if isinstance(role, str):
                names.add(role.strip().upper())

            elif isinstance(role, dict):
                name = (
                    role.get("role_name")
                    or role.get("name")
                )

                if name:
                    names.add(str(name).strip().upper())

            else:
                name = getattr(role, "role_name", None)

                if name:
                    names.add(str(name).strip().upper())

        return names

    def _query_params(self):
        sql = self.MODULES[self.feature][1]
        role_names = self._get_role_names()

        doctor_modules = {
            "Appointments",
            "Medical Records",
            "Prescriptions"
        }

        if self.feature == "Laboratory Results":

            if "LABORATORY_STAFF" in role_names:
                return sql, None

            if "DOCTOR" in role_names:
                return self._get_doctor_query(sql)

            raise PermissionError(
                "You do not have permission to view laboratory results."
            )

        if self.feature in doctor_modules:

            if "DOCTOR" not in role_names:
                raise PermissionError(
                    "This module is available to doctors only."
                )

            return self._get_doctor_query(sql)

        return sql, None

    def _get_doctor_query(self, sql):
        """Find the doctor profile linked to the logged-in user."""

        user_id = self.user.get("user_id")

        if user_id is None:
            raise ValueError(
                "The logged-in user ID is missing."
            )

        connection = self.database_connection.connect()

        if connection is None:
            raise ConnectionError(
                "Unable to connect to the database."
            )

        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT d.doctor_id
                    FROM doctors d
                    JOIN staff s
                        ON s.staff_id = d.staff_id
                    WHERE s.user_id = %s
                    """,
                    (user_id,)
                )

                row = cursor.fetchone()

        except Exception:
            self._recover_transaction()
            raise

        if not row:
            raise PermissionError(
                "This doctor account is not linked to a doctor profile. "
                "Please check the staff and doctor records."
            )

        doctor_id = row[0]

        if self.feature == "Laboratory Results":
            sql = sql.replace(
                "ORDER BY lr.request_date DESC",
                """
                WHERE lr.doctor_id = %s
                ORDER BY lr.request_date DESC
                """
            )

        return sql, (doctor_id,)

    def _recover_transaction(self):
        """Recover the shared connection after a failed query."""

        try:
            self.database_connection.rollback()

        except Exception as rollback_error:
            print(
                "Database rollback failed:",
                rollback_error
            )

    def load_records(self):
        sql = self.MODULES[self.feature][1]

        if sql is None:
            self.records = []
            self.columns = ["Information"]

            self.table.clear()
            self.table.setColumnCount(1)
            self.table.setHorizontalHeaderLabels(
                self.columns
            )
            self.table.setRowCount(1)

            self.table.setItem(
                0,
                0,
                QTableWidgetItem(
                    self.MODULES[self.feature][2]
                )
            )
            return

        try:
            sql, params = self._query_params()

            connection = self.database_connection.connect()

            if connection is None:
                raise ConnectionError(
                    "Unable to connect to the database."
                )

            with connection.cursor(
                cursor_factory=RealDictCursor
            ) as cursor:

                cursor.execute(sql, params or ())

                self.columns = [
                    column.name
                    for column in cursor.description
                ]

                self.records = [
                    dict(row)
                    for row in cursor.fetchall()
                ]

            self.apply_search()

            self.description.setText(
                self.MODULES[self.feature][2]
                + (
                    "\n\nNo records found for this module."
                    if not self.records
                    else ""
                )
            )

        except Exception as error:
            self._recover_transaction()

            self.records = []
            self.columns = []

            self.table.clear()
            self.table.setRowCount(0)
            self.table.setColumnCount(0)

            QMessageBox.critical(
                self,
                "Database Error",
                f"Unable to load {self.feature}.\n\n{error}"
            )

    def apply_search(self):
        term = (
            self.search_input.text().strip().lower()
            if hasattr(self, "search_input")
            else ""
        )

        visible = [
            record
            for record in self.records
            if (
                not term
                or term in " ".join(
                    str(value)
                    for value in record.values()
                    if value is not None
                ).lower()
            )
        ]

        self.table.clear()
        self.table.setColumnCount(
            len(self.columns)
        )
        self.table.setRowCount(
            len(visible)
        )

        self.table.setHorizontalHeaderLabels(
            [
                column.replace("_", " ").title()
                for column in self.columns
            ]
        )

        for row_index, record in enumerate(visible):
            for col_index, key in enumerate(self.columns):

                value = record.get(key)

                display_value = (
                    "Not recorded"
                    if value is None
                    else str(value)
                )

                item = QTableWidgetItem(
                    display_value
                )

                item.setFlags(
                    item.flags()
                    & ~Qt.ItemFlag.ItemIsEditable
                )

                self.table.setItem(
                    row_index,
                    col_index,
                    item
                )

        self.table.resizeColumnsToContents()
        self.table.setAlternatingRowColors(True)

    def show_details(self, row, _column):
        term = (
            self.search_input.text().strip().lower()
        )

        visible = [
            record
            for record in self.records
            if (
                not term
                or term in " ".join(
                    str(value)
                    for value in record.values()
                    if value is not None
                ).lower()
            )
        ]

        if 0 <= row < len(visible):
            dialog = RecordDetailsDialog(
                self.feature,
                visible[row],
                self
            )
            dialog.exec()