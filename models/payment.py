class Payment:
    """Represents a payment made by a hospital patient."""

    def __init__(
        self,
        payment_id,
        invoice_id,
        received_by,
        payment_amount,
        payment_method,
        payment_date=None,
        payment_status="CONFIRMED",
        payment_reference=None
    ):
        self.payment_id = payment_id
        self.invoice_id = invoice_id
        self.received_by = received_by
        self.payment_amount = payment_amount
        self.payment_method = payment_method
        self.payment_date = payment_date
        self.payment_status = payment_status
        self.payment_reference = payment_reference

    def display_information(self):
        return (
            f"Payment ID: {self.payment_id}\n"
            f"Invoice ID: {self.invoice_id}\n"
            f"Received By (Staff ID): {self.received_by}\n"
            f"Amount Paid: Le {self.payment_amount:,.2f}\n"
            f"Payment Method: {self.payment_method}\n"
            f"Payment Date: {self.payment_date}\n"
            f"Payment Status: {self.payment_status}\n"
            f"Reference: {self.payment_reference}"
        )