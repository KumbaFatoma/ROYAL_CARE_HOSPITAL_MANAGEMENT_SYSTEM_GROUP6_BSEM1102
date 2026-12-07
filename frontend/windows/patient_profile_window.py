from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QPushButton,
    QMessageBox,
    QFrame,
    QScrollArea
)

from PyQt6.QtCore import Qt


class PatientProfileWindow(QMainWindow):
    """Displays the profile of the logged-in patient."""

    def __init__(self, patient_service, user_id):
        super().__init__()

        self.patient_service = patient_service
        self.user_id = user_id

        self.setWindowTitle("Royal Care Hospital - My Profile")
        self.setMinimumSize(850, 700)
        self.resize(1050, 780)

        self.setup_ui()

    def setup_ui(self):
        central_widget = QWidget()
        central_widget.setObjectName("profileCentral")

        central_widget.setStyleSheet("""
            QWidget#profileCentral {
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

            QFrame#profileCard {
                background-color: white;
                border: 1px solid #E2EBE4;
                border-radius: 12px;
            }

            QLabel#sectionTitle {
                color: #176B45;
                font-size: 15px;
                font-weight: bold;
            }

            QLabel#fieldLabel {
                color: #78877E;
                font-size: 11px;
                font-weight: bold;
            }

            QLabel#fieldValue {
                color: #244B37;
                font-size: 13px;
                font-weight: 500;
            }

            QLabel#patientId {
                color: #C49A45;
                font-size: 13px;
                font-weight: bold;
            }

            QPushButton {
                background-color: #176B45;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 11px 28px;
                font-size: 12px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #104D34;
            }
        """)

        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(28, 24, 28, 22)
        main_layout.setSpacing(17)

        # Header
        header = QFrame()
        header.setObjectName("headerCard")

        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(25, 20, 25, 20)
        header_layout.setSpacing(6)

        title = QLabel("MY PATIENT PROFILE")
        title.setObjectName("pageTitle")

        subtitle = QLabel(
            "ROYAL CARE HOSPITAL  |  PERSONAL INFORMATION"
        )
        subtitle.setObjectName("pageSubtitle")

        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)

        main_layout.addWidget(header)

        try:
            patient = self.patient_service.get_patient_by_user_id(
                self.user_id
            )

            if patient is None:
                QMessageBox.information(
                    self,
                    "Profile Not Found",
                    "No patient profile is linked to this account."
                )
                close_button = QPushButton("CLOSE")
                close_button.clicked.connect(self.close)
                main_layout.addWidget(
                    close_button,
                    alignment=Qt.AlignmentFlag.AlignRight
                )
                return

            # Patient identity card
            identity_card = QFrame()
            identity_card.setObjectName("profileCard")

            identity_layout = QHBoxLayout(identity_card)
            identity_layout.setContentsMargins(22, 18, 22, 18)

            identity_details = QVBoxLayout()
            identity_details.setSpacing(5)

            full_name = QLabel(
                f"{patient['first_name']} {patient['last_name']}"
            )
            full_name.setStyleSheet("""
                color: #176B45;
                font-size: 21px;
                font-weight: bold;
            """)

            patient_id = QLabel(
                f"PATIENT ID: {patient['patient_id']}"
            )
            patient_id.setObjectName("patientId")

            identity_details.addWidget(full_name)
            identity_details.addWidget(patient_id)

            identity_layout.addLayout(identity_details)
            identity_layout.addStretch()

            status_text = patient.get("patient_status", "ACTIVE")
            status_label = QLabel(str(status_text).upper())
            status_label.setStyleSheet("""
                background-color: #E5F3E9;
                color: #176B45;
                border-radius: 10px;
                padding: 7px 13px;
                font-size: 10px;
                font-weight: bold;
            """)

            identity_layout.addWidget(status_label)

            main_layout.addWidget(identity_card)

            # Scrollable profile information
            scroll = QScrollArea()
            scroll.setWidgetResizable(True)
            scroll.setFrameShape(QFrame.Shape.NoFrame)
            scroll.setStyleSheet("""
                QScrollArea {
                    background: transparent;
                    border: none;
                }
                QScrollBar:vertical {
                    background: #EAF1EC;
                    width: 9px;
                    border-radius: 4px;
                }
                QScrollBar::handle:vertical {
                    background: #A9C6B2;
                    border-radius: 4px;
                    min-height: 25px;
                }
                QScrollBar::add-line:vertical,
                QScrollBar::sub-line:vertical {
                    height: 0px;
                }
            """)

            content = QWidget()
            content_layout = QVBoxLayout(content)
            content_layout.setContentsMargins(0, 2, 5, 2)
            content_layout.setSpacing(14)

            sections = [
                (
                    "PERSONAL INFORMATION",
                    [
                        ("Full Name", None),
                        ("Date of Birth", "date_of_birth"),
                        ("Gender", "gender"),
                        ("Blood Group", "blood_group")
                    ]
                ),
                (
                    "CONTACT INFORMATION",
                    [
                        ("Phone Number", "phone_number"),
                        ("Email Address", "email"),
                        ("Residential Address", "residential_address")
                    ]
                ),
                (
                    "EMERGENCY CONTACT",
                    [
                        ("Contact Name", "emergency_contact_name"),
                        ("Emergency Phone", "emergency_contact_phone")
                    ]
                ),
                (
                    "REGISTRATION INFORMATION",
                    [
                        ("Registration Date", "registration_date")
                    ]
                )
            ]

            for section_title, fields in sections:
                section_card = QFrame()
                section_card.setObjectName("profileCard")

                section_layout = QVBoxLayout(section_card)
                section_layout.setContentsMargins(20, 17, 20, 18)
                section_layout.setSpacing(13)

                heading = QLabel(section_title)
                heading.setObjectName("sectionTitle")

                section_layout.addWidget(heading)

                grid = QGridLayout()
                grid.setHorizontalSpacing(25)
                grid.setVerticalSpacing(16)

                for index, (label_text, field) in enumerate(fields):
                    if field is None:
                        value = (
                            f"{patient['first_name']} "
                            f"{patient['last_name']}"
                        )
                    else:
                        value = patient.get(field)

                    if value is None or value == "":
                        value = "Not provided"
                    else:
                        value = str(value)

                    field_container = QVBoxLayout()
                    field_container.setSpacing(5)

                    field_label = QLabel(label_text.upper())
                    field_label.setObjectName("fieldLabel")

                    field_value = QLabel(value)
                    field_value.setObjectName("fieldValue")
                    field_value.setWordWrap(True)
                    field_value.setTextInteractionFlags(
                        Qt.TextInteractionFlag.TextSelectableByMouse
                    )

                    field_container.addWidget(field_label)
                    field_container.addWidget(field_value)

                    grid.addLayout(
                        field_container,
                        index // 2,
                        index % 2
                    )

                section_layout.addLayout(grid)
                content_layout.addWidget(section_card)

            content_layout.addStretch()

            scroll.setWidget(content)
            main_layout.addWidget(scroll, 1)

        except Exception as error:
            QMessageBox.critical(
                self,
                "Profile Error",
                f"Unable to load patient profile:\n{error}"
            )

        # Footer
        footer_layout = QHBoxLayout()

        footer = QLabel(
            "ROYAL CARE HOSPITAL  |  PATIENT PORTAL"
        )
        footer.setStyleSheet("""
            color: #89968D;
            font-size: 10px;
        """)

        close_button = QPushButton("CLOSE")
        close_button.setMinimumWidth(130)
        close_button.clicked.connect(self.close)

        footer_layout.addWidget(footer)
        footer_layout.addStretch()
        footer_layout.addWidget(close_button)

        main_layout.addLayout(footer_layout)