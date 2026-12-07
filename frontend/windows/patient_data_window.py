from datetime import datetime
from html import escape

from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QPushButton,
    QHeaderView,
    QDialog,
    QScrollArea,
    QFileDialog,
    QMessageBox,
    QFrame
)

from PyQt6.QtCore import Qt

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    LongTable,
    TableStyle
)


class PatientDataWindow(QMainWindow):
    """Displays patient records and allows PDF downloads."""

    def __init__(self, title, columns, records):
        super().__init__()

        self.title_text = title
        self.columns = columns
        self.records = records

        self.setWindowTitle(
            f"Royal Care Hospital - {title}"
        )
        self.setMinimumSize(1100, 650)
        self.resize(1250, 780)

        self.setup_ui()

    def setup_ui(self):
        central = QWidget()
        central.setObjectName("patientDataCentral")

        central.setStyleSheet("""
            QWidget#patientDataCentral {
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
                padding: 13px 9px;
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

            QScrollBar::add-line:horizontal,
            QScrollBar::sub-line:horizontal,
            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                width: 0;
                height: 0;
            }

            QPushButton {
                border: none;
                border-radius: 8px;
                padding: 11px 20px;
                font-size: 11px;
                font-weight: bold;
            }

            QPushButton#downloadButton {
                background-color: #176B45;
                color: white;
            }

            QPushButton#downloadButton:hover {
                background-color: #104D34;
            }

            QPushButton#downloadButton:disabled {
                background-color: #AAB9AF;
                color: white;
            }

            QPushButton#closeButton {
                background-color: white;
                color: #176B45;
                border: 1px solid #176B45;
            }

            QPushButton#closeButton:hover {
                background-color: #EAF3ED;
            }

            QLabel#instruction {
                color: #78877E;
                font-size: 11px;
            }

            QLabel#footer {
                color: #89968D;
                font-size: 10px;
            }
        """)

        self.setCentralWidget(central)

        layout = QVBoxLayout(central)
        layout.setContentsMargins(25, 23, 25, 20)
        layout.setSpacing(15)

        # Header
        header_card = QFrame()
        header_card.setObjectName("headerCard")

        header_layout = QVBoxLayout(header_card)
        header_layout.setContentsMargins(24, 19, 24, 19)
        header_layout.setSpacing(6)

        heading = QLabel(self.title_text.upper())
        heading.setObjectName("pageTitle")

        subtitle = QLabel(
            "ROYAL CARE HOSPITAL  |  PATIENT PORTAL"
        )
        subtitle.setObjectName("pageSubtitle")

        header_layout.addWidget(heading)
        header_layout.addWidget(subtitle)

        layout.addWidget(header_card)

        # Records information
        record_count = QLabel(
            f"{len(self.records)} record(s) available"
        )
        record_count.setStyleSheet("""
            color: #52665A;
            font-size: 12px;
            font-weight: bold;
            padding: 2px;
        """)

        layout.addWidget(record_count)

        # Table container
        table_card = QFrame()
        table_card.setObjectName("tableCard")

        table_layout = QVBoxLayout(table_card)
        table_layout.setContentsMargins(12, 12, 12, 12)

        self.table = QTableWidget(
            len(self.records),
            len(self.columns)
        )

        self.table.setHorizontalHeaderLabels(self.columns)

        self.table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.table.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )

        self.table.setAlternatingRowColors(True)
        self.table.setWordWrap(True)
        self.table.setShowGrid(False)

        self.table.verticalHeader().setVisible(False)
        self.table.verticalHeader().setDefaultSectionSize(43)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(
            QHeaderView.ResizeMode.Interactive
        )
        header.setStretchLastSection(True)
        header.setMinimumSectionSize(110)

        self.table.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAsNeeded
        )

        for row_index, record in enumerate(self.records):
            for column_index, value in enumerate(record):
                item = QTableWidgetItem(
                    "" if value is None else str(value)
                )

                item.setTextAlignment(
                    Qt.AlignmentFlag.AlignVCenter
                    | Qt.AlignmentFlag.AlignLeft
                )

                self.table.setItem(
                    row_index,
                    column_index,
                    item
                )

        for index in range(len(self.columns)):
            self.table.setColumnWidth(index, 170)

        self.table.cellDoubleClicked.connect(
            self.show_record_details
        )

        table_layout.addWidget(self.table)
        layout.addWidget(table_card, 1)

        # Instruction
        instruction = QLabel(
            "Double-click any record to view its complete information."
        )
        instruction.setObjectName("instruction")

        layout.addWidget(instruction)

        # Footer and action buttons
        footer_layout = QHBoxLayout()

        footer = QLabel(
            "ROYAL CARE HOSPITAL  |  CONFIDENTIAL PATIENT INFORMATION"
        )
        footer.setObjectName("footer")

        footer_layout.addWidget(footer)
        footer_layout.addStretch()

        download_button = QPushButton("DOWNLOAD PDF")
        download_button.setObjectName("downloadButton")
        download_button.setMinimumSize(155, 43)
        download_button.setEnabled(bool(self.records))
        download_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )
        download_button.clicked.connect(
            self.download_records_pdf
        )

        close_button = QPushButton("CLOSE")
        close_button.setObjectName("closeButton")
        close_button.setMinimumSize(120, 43)
        close_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )
        close_button.clicked.connect(self.close)

        footer_layout.addWidget(download_button)
        footer_layout.addWidget(close_button)

        layout.addLayout(footer_layout)

    def download_records_pdf(self):
        """Export the displayed patient records to PDF."""

        if not self.records:
            QMessageBox.information(
                self,
                "No Records",
                "There are no records available to download."
            )
            return

        safe_title = "".join(
            character if character.isalnum() else "_"
            for character in self.title_text
        )

        default_filename = (
            f"Royal_Care_{safe_title}.pdf"
        )

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Patient Records",
            default_filename,
            "PDF Files (*.pdf)"
        )

        if not file_path:
            return

        if not file_path.lower().endswith(".pdf"):
            file_path += ".pdf"

        try:
            self.create_records_pdf(file_path)

            QMessageBox.information(
                self,
                "Download Successful",
                f"Your records have been saved successfully:\n\n"
                f"{file_path}"
            )

        except Exception as error:
            QMessageBox.critical(
                self,
                "PDF Export Error",
                f"Unable to generate the PDF file.\n\n{error}"
            )

    def create_records_pdf(self, file_path):
        """Create a formatted PDF containing the displayed records."""

        page_size = landscape(A4)

        document = SimpleDocTemplate(
            file_path,
            pagesize=page_size,
            rightMargin=12 * mm,
            leftMargin=12 * mm,
            topMargin=15 * mm,
            bottomMargin=15 * mm
        )

        styles = getSampleStyleSheet()

        hospital_style = ParagraphStyle(
            "HospitalHeading",
            parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=19,
            leading=23,
            textColor=colors.HexColor("#176B45"),
            alignment=TA_CENTER,
            spaceAfter=6
        )

        section_style = ParagraphStyle(
            "SectionHeading",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=13,
            textColor=colors.HexColor("#176B45"),
            alignment=TA_CENTER,
            spaceAfter=12
        )

        normal_style = ParagraphStyle(
            "RecordText",
            parent=styles["Normal"],
            fontName="Helvetica",
            fontSize=8,
            leading=11,
            textColor=colors.HexColor("#263238"),
            wordWrap="CJK"
        )

        header_style = ParagraphStyle(
            "TableHeader",
            parent=normal_style,
            fontName="Helvetica-Bold",
            fontSize=8,
            leading=10,
            textColor=colors.white,
            alignment=TA_CENTER
        )

        story = []

        story.append(
            Paragraph(
                "ROYAL CARE HOSPITAL",
                hospital_style
            )
        )

        story.append(
            Paragraph(
                escape(self.title_text.upper()),
                section_style
            )
        )

        generated_at = datetime.now().strftime(
            "%d %B %Y, %I:%M %p"
        )

        story.append(
            Paragraph(
                f"<b>Generated:</b> {generated_at}",
                normal_style
            )
        )

        story.append(Spacer(1, 12))

        table_data = [
            [
                Paragraph(
                    escape(str(column)),
                    header_style
                )
                for column in self.columns
            ]
        ]

        for record in self.records:
            row = []

            for value in record:
                if value is None or str(value).strip() == "":
                    display_value = "Not provided"
                else:
                    display_value = escape(str(value))
                    display_value = display_value.replace(
                        "\n",
                        "<br/>"
                    )

                row.append(
                    Paragraph(
                        display_value,
                        normal_style
                    )
                )

            table_data.append(row)

        available_width = (
            page_size[0]
            - document.leftMargin
            - document.rightMargin
        )

        column_count = max(len(self.columns), 1)
        column_width = available_width / column_count

        records_table = LongTable(
            table_data,
            colWidths=[column_width] * column_count,
            repeatRows=1,
            hAlign="LEFT"
        )

        records_table.setStyle(
            TableStyle([
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.HexColor("#176B45")
                ),
                (
                    "TEXTCOLOR",
                    (0, 0),
                    (-1, 0),
                    colors.white
                ),
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    colors.HexColor("#D5E2D9")
                ),
                (
                    "ROWBACKGROUNDS",
                    (0, 1),
                    (-1, -1),
                    [
                        colors.white,
                        colors.HexColor("#EAF3ED")
                    ]
                ),
                (
                    "VALIGN",
                    (0, 0),
                    (-1, -1),
                    "TOP"
                ),
                (
                    "LEFTPADDING",
                    (0, 0),
                    (-1, -1),
                    5
                ),
                (
                    "RIGHTPADDING",
                    (0, 0),
                    (-1, -1),
                    5
                ),
                (
                    "TOPPADDING",
                    (0, 0),
                    (-1, -1),
                    7
                ),
                (
                    "BOTTOMPADDING",
                    (0, 0),
                    (-1, -1),
                    7
                )
            ])
        )

        story.append(records_table)
        story.append(Spacer(1, 15))

        story.append(
            Paragraph(
                "CONFIDENTIAL - For the patient's personal records.",
                normal_style
            )
        )

        document.build(story)

    def show_record_details(self, row, column):
        """Display all fields for the selected patient record."""

        if row < 0 or row >= len(self.records):
            return

        dialog = QDialog(self)
        dialog.setWindowTitle(
            f"Royal Care Hospital - {self.title_text}"
        )
        dialog.resize(700, 620)

        dialog.setStyleSheet("""
            QDialog {
                background-color: #F3F7F4;
                font-family: "Segoe UI";
            }

            QFrame#detailCard {
                background-color: white;
                border: 1px solid #E2EBE4;
                border-radius: 9px;
            }

            QLabel#detailHeading {
                color: #176B45;
                font-size: 21px;
                font-weight: bold;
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

        main_layout = QVBoxLayout(dialog)
        main_layout.setContentsMargins(24, 24, 24, 22)
        main_layout.setSpacing(14)

        heading = QLabel("COMPLETE RECORD DETAILS")
        heading.setObjectName("detailHeading")

        main_layout.addWidget(heading)

        subtitle = QLabel(self.title_text)
        subtitle.setStyleSheet(
            "color: #78877E; font-size: 12px;"
        )

        main_layout.addWidget(subtitle)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)

        content = QWidget()
        details_layout = QVBoxLayout(content)
        details_layout.setSpacing(10)

        record = self.records[row]

        for name, value in zip(self.columns, record):
            card = QFrame()
            card.setObjectName("detailCard")

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(15, 12, 15, 12)
            card_layout.setSpacing(5)

            field_name = QLabel(str(name).upper())
            field_name.setObjectName("detailLabel")

            display_value = (
                str(value)
                if value is not None and str(value).strip()
                else "Not provided"
            )

            field_value = QLabel(display_value)
            field_value.setObjectName("detailValue")
            field_value.setWordWrap(True)
            field_value.setTextInteractionFlags(
                Qt.TextInteractionFlag.TextSelectableByMouse
            )

            card_layout.addWidget(field_name)
            card_layout.addWidget(field_value)

            details_layout.addWidget(card)

        details_layout.addStretch()

        scroll.setWidget(content)
        main_layout.addWidget(scroll, 1)

        close_button = QPushButton("CLOSE")
        close_button.clicked.connect(dialog.accept)

        main_layout.addWidget(
            close_button,
            alignment=Qt.AlignmentFlag.AlignRight
        )

        dialog.exec()