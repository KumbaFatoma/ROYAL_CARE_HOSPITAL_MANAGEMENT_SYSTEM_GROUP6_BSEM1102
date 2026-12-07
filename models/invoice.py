class Invoice:
    """Represents a hospital invoice."""

    def __init__(
        self,
        invoice_id,
        invoice_number,
        patient_id,
        invoice_date=None,
        due_date=None,
        invoice_status="UNPAID",
        notes=None,
        items=None
    ):
        self.invoice_id = invoice_id
        self.invoice_number = invoice_number
        self.patient_id = patient_id
        self.invoice_date = invoice_date
        self.due_date = due_date
        self.invoice_status = invoice_status
        self.notes = notes
        self.items = items if items is not None else []

    def add_item(self, description, quantity, unit_price):
        if quantity <= 0 or unit_price < 0:
            raise ValueError("Invalid quantity or unit price.")

        item = {
            "description": description,
            "quantity": quantity,
            "unit_price": unit_price,
            "total_price": quantity * unit_price
        }

        self.items.append(item)

    def calculate_total(self):
        return sum(item["total_price"] for item in self.items)

    def display_information(self):
        return (
            f"Invoice ID: {self.invoice_id}\n"
            f"Invoice Number: {self.invoice_number}\n"
            f"Patient ID: {self.patient_id}\n"
            f"Invoice Date: {self.invoice_date}\n"
            f"Due Date: {self.due_date}\n"
            f"Status: {self.invoice_status}\n"
            f"Total Amount: Le {self.calculate_total():,.2f}\n"
            f"Notes: {self.notes}"
        )