from datetime import datetime


class LabResult:
    """Represents a laboratory test result."""

    VALID_STATUSES = ("PENDING", "VERIFIED", "REJECTED")

    def __init__(
        self,
        lab_result_id,
        lab_request_item_id,
        performed_by,
        result_value=None,
        unit=None,
        reference_range=None,
        interpretation=None,
        result_date=None,
        verification_status="PENDING",
        verified_by=None,
        verified_at=None
    ):
        if verification_status not in self.VALID_STATUSES:
            raise ValueError("Invalid verification status.")

        self.lab_result_id = lab_result_id
        self.lab_request_item_id = lab_request_item_id
        self.performed_by = performed_by
        self.result_value = result_value
        self.unit = unit
        self.reference_range = reference_range
        self.interpretation = interpretation
        self.result_date = result_date or datetime.now()
        self.verification_status = verification_status
        self.verified_by = verified_by
        self.verified_at = verified_at

    def verify_result(self, staff_id):
        if self.verification_status != "PENDING":
            return False

        if staff_id is None:
            raise ValueError("A verifying staff member is required.")

        self.verification_status = "VERIFIED"
        self.verified_by = staff_id
        self.verified_at = datetime.now()
        return True

    def display_information(self):
        return (
            f"Lab Result ID: {self.lab_result_id}\n"
            f"Request Item ID: {self.lab_request_item_id}\n"
            f"Performed By: {self.performed_by}\n"
            f"Result: {self.result_value}\n"
            f"Unit: {self.unit}\n"
            f"Reference Range: {self.reference_range}\n"
            f"Interpretation: {self.interpretation}\n"
            f"Result Date: {self.result_date}\n"
            f"Verification Status: {self.verification_status}\n"
            f"Verified By: {self.verified_by}\n"
            f"Verified At: {self.verified_at}"
        )