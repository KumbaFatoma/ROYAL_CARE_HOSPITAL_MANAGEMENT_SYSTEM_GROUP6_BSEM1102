from datetime import datetime


class LabRequest:
    """Represents a laboratory test request."""

    VALID_STATUSES = (
        "PENDING",
        "IN_PROGRESS",
        "COMPLETED",
        "CANCELLED"
    )

    def __init__(
        self,
        lab_request_id,
        patient_id,
        doctor_id,
        medical_record_id=None,
        request_date=None,
        request_status="PENDING",
        clinical_notes=None
    ):
        if request_status not in self.VALID_STATUSES:
            raise ValueError("Invalid laboratory request status.")

        self.lab_request_id = lab_request_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.medical_record_id = medical_record_id
        self.request_date = request_date or datetime.now()
        self.request_status = request_status
        self.clinical_notes = clinical_notes

    def update_status(self, new_status):
        if new_status not in self.VALID_STATUSES:
            raise ValueError("Invalid laboratory request status.")

        if self.request_status in ("COMPLETED", "CANCELLED"):
            return False

        self.request_status = new_status
        return True

    def display_information(self):
        return (
            f"Lab Request ID: {self.lab_request_id}\n"
            f"Patient ID: {self.patient_id}\n"
            f"Doctor ID: {self.doctor_id}\n"
            f"Medical Record ID: {self.medical_record_id}\n"
            f"Request Date: {self.request_date}\n"
            f"Status: {self.request_status}\n"
            f"Clinical Notes: {self.clinical_notes}"
        )