class Medication:
    """Represents a medication in the Royal Care pharmacy."""

    def __init__(
        self,
        medication_id,
        medication_name,
        generic_name=None,
        medication_category=None,
        manufacturer=None,
        dosage_form=None,
        strength=None,
        unit_price=0.00,
        stock_quantity=0,
        reorder_level=0,
        expiry_date=None,
        medication_status="ACTIVE"
    ):
        self.medication_id = medication_id
        self.medication_name = medication_name
        self.generic_name = generic_name
        self.medication_category = medication_category
        self.manufacturer = manufacturer
        self.dosage_form = dosage_form
        self.strength = strength
        self.unit_price = unit_price
        self.stock_quantity = stock_quantity
        self.reorder_level = reorder_level
        self.expiry_date = expiry_date
        self.medication_status = medication_status

    def display_information(self):
        return (
            f"Medication ID: {self.medication_id}\n"
            f"Name: {self.medication_name}\n"
            f"Generic Name: {self.generic_name}\n"
            f"Category: {self.medication_category}\n"
            f"Manufacturer: {self.manufacturer}\n"
            f"Dosage Form: {self.dosage_form}\n"
            f"Strength: {self.strength}\n"
            f"Unit Price: Le {self.unit_price:,.2f}\n"
            f"Stock Quantity: {self.stock_quantity}\n"
            f"Reorder Level: {self.reorder_level}\n"
            f"Expiry Date: {self.expiry_date}\n"
            f"Status: {self.medication_status}"
        )

    def needs_restocking(self):
        return self.stock_quantity <= self.reorder_level