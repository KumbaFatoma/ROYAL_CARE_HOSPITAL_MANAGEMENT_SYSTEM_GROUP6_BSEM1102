class LabRequestItem:
    """Represents an individual test in a laboratory request."""

    VALID_STATUSES = (
        "PENDING",
        "IN_PROGRESS",
        "COMPLETED",
        "CANCELLED"
    )

    def __init__(
        self,
        request_item_id,
        lab_request_id,
        lab_test_id,
        test_price,
        item_status="PENDING"
    ):
        if test_price < 0:
            raise ValueError("Test price cannot be negative.")

        if item_status not in self.VALID_STATUSES:
            raise ValueError("Invalid laboratory item status.")

        self.request_item_id = request_item_id
        self.lab_request_id = lab_request_id
        self.lab_test_id = lab_test_id
        self.test_price = test_price
        self.item_status = item_status

    def update_status(self, new_status):
        if new_status not in self.VALID_STATUSES:
            raise ValueError("Invalid laboratory item status.")

        if self.item_status in ("COMPLETED", "CANCELLED"):
            return False

        self.item_status = new_status
        return True

    def display_information(self):
        return (
            f"Request Item ID: {self.request_item_id}\n"
            f"Lab Request ID: {self.lab_request_id}\n"
            f"Lab Test ID: {self.lab_test_id}\n"
            f"Test Price: Le {self.test_price:,.2f}\n"
            f"Status: {self.item_status}"
        )