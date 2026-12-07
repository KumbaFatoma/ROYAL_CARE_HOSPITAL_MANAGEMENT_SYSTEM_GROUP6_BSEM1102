from datetime import datetime


class Admission:
    """Represents a patient's hospital admission."""

    def __init__(
        self,
        admission_id,
        patient_id,
        room_id,
        doctor_id,
        admission_date=None,
        discharge_date=None,
        admission_reason=None,
        admission_status="ADMITTED"
    ):
        self.admission_id = admission_id
        self.patient_id = patient_id
        self.room_id = room_id
        self.doctor_id = doctor_id
        self.admission_date = admission_date or datetime.now()
        self.discharge_date = discharge_date
        self.admission_reason = admission_reason
        self.admission_status = admission_status

    def discharge_patient(self):
        if self.admission_status != "ADMITTED":
            return False

        self.discharge_date = datetime.now()
        self.admission_status = "DISCHARGED"
        return True

    def display_information(self):
        return (
            f"Admission ID: {self.admission_id}\n"
            f"Patient ID: {self.patient_id}\n"
            f"Room ID: {self.room_id}\n"
            f"Doctor ID: {self.doctor_id}\n"
            f"Admission Date: {self.admission_date}\n"
            f"Discharge Date: {self.discharge_date}\n"
            f"Reason: {self.admission_reason}\n"
            f"Status: {self.admission_status}"
        )