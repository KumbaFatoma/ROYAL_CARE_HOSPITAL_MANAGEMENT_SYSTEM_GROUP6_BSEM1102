class InvoiceItem:
    """Represents an individual charge on a hospital invoice."""

    def __init__(
        self,
        invoice_item_id,
        invoice_id,
        description,
        category,
        quantity,
        unit_price
    ):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        if unit_price < 0:
            raise ValueError("Unit price cannot be negative.")

        self.invoice_item_id = invoice_item_id
        self.invoice_id = invoice_id
        self.description = description
        self.category = category
        self.quantity = quantity
        self.unit_price = unit_price

    def calculate_total(self):
        return self.quantity * self.unit_price

    def display_information(self):
        return (
            f"Invoice Item ID: {self.invoice_item_id}\n"
            f"Invoice ID: {self.invoice_id}\n"
            f"Description: {self.description}\n"
            f"Category: {self.category}\n"
            f"Quantity: {self.quantity}\n"
            f"Unit Price: Le {self.unit_price:,.2f}\n"
            f"Total Price: Le {self.calculate_total():,.2f}"
        )