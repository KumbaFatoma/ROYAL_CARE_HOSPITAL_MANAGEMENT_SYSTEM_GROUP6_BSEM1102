class LabTest:
    """Represents a laboratory test offered by Royal Care Hospital."""

    def __init__(
        self,
        lab_test_id,
        test_name,
        category=None,
        description=None,
        price=0.00,
        normal_range=None,
        preparation_instructions=None,
        status="ACTIVE"
    ):
        if price < 0:
            raise ValueError("Test price cannot be negative.")

        self.lab_test_id = lab_test_id
        self.test_name = test_name
        self.category = category
        self.description = description
        self.price = price
        self.normal_range = normal_range
        self.preparation_instructions = preparation_instructions
        self.status = status

    def display_information(self):
        return (
            f"Lab Test ID: {self.lab_test_id}\n"
            f"Test Name: {self.test_name}\n"
            f"Category: {self.category}\n"
            f"Description: {self.description}\n"
            f"Price: Le {self.price:,.2f}\n"
            f"Normal Range: {self.normal_range}\n"
            f"Preparation: {self.preparation_instructions}\n"
            f"Status: {self.status}"
        )

    def is_available(self):
        return self.status == "ACTIVE"