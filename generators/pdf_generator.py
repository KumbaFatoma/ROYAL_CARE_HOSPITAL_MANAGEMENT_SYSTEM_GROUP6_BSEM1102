import os

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    KeepTogether
)


class PDFGenerator:
    """
    Generates professional PDF documents for Royal Care Hospital.
    """

    def __init__(self, output_directory="documents/generated"):
        self.output_directory = output_directory
        os.makedirs(self.output_directory, exist_ok=True)

        self.styles = getSampleStyleSheet()

        self.styles.add(
            ParagraphStyle(
                name="HospitalTitle",
                parent=self.styles["Title"],
                fontSize=20,
                alignment=TA_CENTER,
                textColor=colors.HexColor("#176B45"),
                spaceAfter=8
            )
        )

        self.styles.add(
            ParagraphStyle(
                name="SectionHeading",
                parent=self.styles["Heading2"],
                fontSize=12,
                textColor=colors.HexColor("#176B45"),
                spaceBefore=10,
                spaceAfter=6
            )
        )

    def add_page_footer(self, canvas, document):
        """
        Add a professional footer to every PDF page.
        """

        canvas.saveState()

        page_width, page_height = A4

        canvas.setStrokeColor(colors.HexColor("#176B45"))
        canvas.setLineWidth(0.7)

        canvas.line(
            20 * mm,
            15 * mm,
            page_width - 20 * mm,
            15 * mm
        )

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.grey)

        canvas.drawString(
            20 * mm,
            10 * mm,
            "ROYAL CARE HOSPITAL | CONFIDENTIAL MEDICAL DOCUMENT"
        )

        canvas.drawRightString(
            page_width - 20 * mm,
            10 * mm,
            f"Page {document.page}"
        )

        canvas.restoreState()

    def generate_pdf(self, document_name, title, sections):
        """
        Generate a PDF document containing the supplied sections.
        """

        if not isinstance(document_name, str) or not document_name.strip():
            raise ValueError("Document name is required.")

        if not isinstance(title, str) or not title.strip():
            raise ValueError("Document title is required.")

        if not isinstance(sections, list) or not sections:
            raise ValueError("At least one document section is required.")

        filename = os.path.basename(document_name.strip())

        if not filename.lower().endswith(".pdf"):
            filename += ".pdf"

        file_path = os.path.join(self.output_directory, filename)

        document = SimpleDocTemplate(
            file_path,
            pagesize=A4,
            rightMargin=20 * mm,
            leftMargin=20 * mm,
            topMargin=20 * mm,
            bottomMargin=20 * mm
        )

        content = []

        content.append(Paragraph("ROYAL CARE HOSPITAL", self.styles["HospitalTitle"]))
        content.append(Paragraph(title, self.styles["Heading1"]))
        content.append(Spacer(1, 12))

        for section in sections:
            if not isinstance(section, dict):
                raise ValueError("Each section must be a dictionary.")

            heading = section.get("heading", "")
            body = section.get("body", "")

            if heading:
                content.append(
                    Paragraph(str(heading), self.styles["SectionHeading"])
                )

            if isinstance(body, list):
                table_data = [
                    [str(item) for item in row]
                    for row in body
                ]

                if table_data:
                    table = Table(table_data, repeatRows=1)

                    table.setStyle(
                        TableStyle([
                            ("BACKGROUND", (0, 0), (-1, 0),
                             colors.HexColor("#176B45")),
                            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                            ("PADDING", (0, 0), (-1, -1), 9),
                            ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#F4F8F5")),
                            ("LINEBELOW", (0, 0), (-1, 0), 1, colors.HexColor("#176B45")),
                            ("TEXTCOLOR", (0, 1), (0, -1), colors.HexColor("#176B45")),
                            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                            ("FONTSIZE", (0, 0), (-1, -1), 9),
                            ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
                        ])
                    )

                    content.append(KeepTogether([table]))

            elif body:
                content.append(
                    Paragraph(str(body), self.styles["BodyText"])
                )

            content.append(Spacer(1, 8))

        document.build(
            content,
            onFirstPage=self.add_page_footer,
            onLaterPages=self.add_page_footer
        )

        return file_path