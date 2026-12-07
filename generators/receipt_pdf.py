from decimal import Decimal

from backend.generators.pdf_generator import PDFGenerator


class ReceiptPDF:
    """Generates patient payment receipt PDFs."""

    def __init__(self):
        self.pdf_generator = PDFGenerator()

    def generate(self, payment):
        if not isinstance(payment, dict):
            raise ValueError("Payment information must be a dictionary.")

        patient_name = (
            f"{payment['patient_first_name']} "
            f"{payment['patient_last_name']}"
        )

        payment_amount = Decimal(str(payment["payment_amount"]))
        invoice_total = Decimal(str(payment["invoice_total"]))
        total_paid = Decimal(str(payment["total_paid"]))

        balance = invoice_total - total_paid

        sections = [
            {
                "heading": "PATIENT INFORMATION",
                "body": [
                    ["Field", "Details"],
                    ["Patient ID", payment["patient_id"]],
                    ["Patient Name", patient_name],
                    ["Phone", payment["patient_phone"] or "Not provided"],
                    ["Email", payment["patient_email"] or "Not provided"],
                    ["Address", payment["patient_address"] or "Not provided"]
                ]
            },
            {
                "heading": "RECEIPT INFORMATION",
                "body": [
                    ["Field", "Details"],
                    ["Receipt Number", payment["payment_reference"] or
                     f"RC-RECEIPT-{payment['payment_id']:05d}"],
                    ["Payment ID", payment["payment_id"]],
                    ["Payment Date", payment["payment_date"]],
                    ["Payment Status", payment["payment_status"]]
                ]
            },
            {
                "heading": "PAYMENT DETAILS",
                "body": [
                    ["Field", "Details"],
                    ["Invoice Number", payment["invoice_number"]],
                    ["Payment Method", payment["payment_method"]],
                    ["Amount Received", f"{payment_amount:.2f}"]
                ]
            },
            {
                "heading": "INVOICE BALANCE SUMMARY",
                "body": [
                    ["Description", "Amount"],
                    ["Invoice Total", f"{invoice_total:.2f}"],
                    ["Total Payments Received", f"{total_paid:.2f}"],
                    ["Outstanding Balance", f"{balance:.2f}"]
                ]
            },
            {
                "heading": "ADDITIONAL NOTES",
                "body": [
                    ["Field", "Details"],
                    ["Notes", payment["notes"] or "No additional notes"]
                ]
            }
        ]

        filename = f"receipt_{payment['payment_id']}.pdf"

        return self.pdf_generator.generate_pdf(
            document_name=filename,
            title="PAYMENT RECEIPT",
            sections=sections
        )