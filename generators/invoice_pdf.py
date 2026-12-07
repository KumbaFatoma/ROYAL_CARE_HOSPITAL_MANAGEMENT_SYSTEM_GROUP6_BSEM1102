from decimal import Decimal

from backend.generators.pdf_generator import PDFGenerator


class InvoicePDF:
    """Generates professional patient invoice PDFs."""

    def __init__(self):
        self.pdf_generator = PDFGenerator()

    def generate(self, invoice):
        if not isinstance(invoice, dict):
            raise ValueError("Invoice information must be a dictionary.")

        patient_name = (
            f"{invoice['patient_first_name']} "
            f"{invoice['patient_last_name']}"
        )

        invoice_total = Decimal(str(invoice["invoice_total"]))
        amount_paid = Decimal(str(invoice["amount_paid"]))
        balance = invoice_total - amount_paid

        invoice_items = invoice.get("invoice_items", [])

        if not isinstance(invoice_items, list):
            raise ValueError("Invoice items must be a list.")

        item_rows = [
            [
                "Description",
                "Category",
                "Quantity",
                "Unit Price",
                "Total"
            ]
        ]

        for item in invoice_items:
            item_rows.append([
                item["description"],
                item["category"],
                item["quantity"],
                f"{Decimal(str(item['unit_price'])):.2f}",
                f"{Decimal(str(item['total_price'])):.2f}"
            ])

        sections = [
            {
                "heading": "PATIENT INFORMATION",
                "body": [
                    ["Field", "Details"],
                    ["Patient ID", invoice["patient_id"]],
                    ["Patient Name", patient_name],
                    ["Phone", invoice["patient_phone"] or "Not provided"],
                    ["Email", invoice["patient_email"] or "Not provided"],
                    ["Address", invoice["patient_address"] or "Not provided"]
                ]
            },
            {
                "heading": "INVOICE INFORMATION",
                "body": [
                    ["Field", "Details"],
                    ["Invoice Number", invoice["invoice_number"]],
                    ["Invoice ID", invoice["invoice_id"]],
                    ["Invoice Date", invoice["invoice_date"]],
                    ["Due Date", invoice["due_date"] or "Not specified"],
                    ["Invoice Status", invoice["invoice_status"]]
                ]
            },
            {
                "heading": "ITEMIZED CHARGES",
                "body": item_rows
            },
            {
                "heading": "PAYMENT SUMMARY",
                "body": [
                    ["Description", "Amount"],
                    ["Invoice Total", f"{invoice_total:.2f}"],
                    ["Amount Paid", f"{amount_paid:.2f}"],
                    ["Outstanding Balance", f"{balance:.2f}"]
                ]
            },
            {
                "heading": "ADDITIONAL NOTES",
                "body": [
                    ["Field", "Details"],
                    ["Notes", invoice["notes"] or "No additional notes"]
                ]
            }
        ]

        filename = f"invoice_{invoice['invoice_id']}.pdf"

        return self.pdf_generator.generate_pdf(
            document_name=filename,
            title="PATIENT INVOICE",
            sections=sections
        )