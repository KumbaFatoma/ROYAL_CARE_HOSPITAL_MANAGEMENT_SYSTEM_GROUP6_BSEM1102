class PrescriptionItem:
    """Represents a medication included in a prescription."""

    def __init__(
        self,
        prescription_item_id,
        prescription_id,
        medication_id,
        dosage,
        frequency,
        duration,
        quantity,
        instructions=None,
        unit_price=0.00
    ):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        if unit_price < 0:
            raise ValueError("Unit price cannot be negative.")

        self.prescription_item_id = prescription_item_id
        self.prescription_id = prescription_id
        self.medication_id = medication_id
        self.dosage = dosage
        self.frequency = frequency
        self.duration = duration
        self.quantity = quantity
        self.instructions = instructions
        self.unit_price = unit_price

    def calculate_total(self):
        return self.quantity * self.unit_price

    def display_information(self):
        return (
            f"Prescription Item ID: {self.prescription_item_id}\n"
            f"Prescription ID: {self.prescription_id}\n"
            f"Medication ID: {self.medication_id}\n"
            f"Dosage: {self.dosage}\n"
            f"Frequency: {self.frequency}\n"
            f"Duration: {self.duration}\n"
            f"Quantity: {self.quantity}\n"
            f"Instructions: {self.instructions}\n"
            f"Unit Price: Le {self.unit_price:,.2f}\n"
            f"Total: Le {self.calculate_total():,.2f}"
        )