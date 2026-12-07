class Prescription:
    """Represents a doctor's prescription for a patient."""

    def __init__(
        self,
        prescription_id,
        patient_id,
        doctor_id,
        medical_record_id=None,
        prescription_date=None,
        prescription_notes=None,
        prescription_status="ACTIVE"
    ):
        self.prescription_id = prescription_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.medical_record_id = medical_record_id
        self.prescription_date = prescription_date
        self.prescription_notes = prescription_notes
        self.prescription_status = prescription_status

    def display_information(self):
        return (
            f"Prescription ID: {self.prescription_id}\n"
            f"Patient ID: {self.patient_id}\n"
            f"Doctor ID: {self.doctor_id}\n"
            f"Medical Record ID: {self.medical_record_id}\n"
            f"Prescription Date: {self.prescription_date}\n"
            f"Notes: {self.prescription_notes}\n"
            f"Status: {self.prescription_status}"
        )

    def mark_as_completed(self):
        if self.prescription_status != "ACTIVE":
            return False

        self.prescription_status = "COMPLETED"
        return True