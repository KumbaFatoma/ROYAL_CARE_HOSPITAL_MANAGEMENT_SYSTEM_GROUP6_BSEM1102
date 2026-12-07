class Appointment:
    """Represents a hospital appointment."""

    def __init__(
        self,
        appointment_id,
        patient_id,
        doctor_id,
        department_id,
        appointment_date,
        start_time,
        end_time,
        reason=None,
        status="SCHEDULED"
    ):
        self.appointment_id = appointment_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.department_id = department_id
        self.appointment_date = appointment_date
        self.start_time = start_time
        self.end_time = end_time
        self.reason = reason
        self.status = status

    def display_information(self):
        return (
            f"Appointment ID: {self.appointment_id}\n"
            f"Patient ID: {self.patient_id}\n"
            f"Doctor ID: {self.doctor_id}\n"
            f"Department ID: {self.department_id}\n"
            f"Date: {self.appointment_date}\n"
            f"Time: {self.start_time} - {self.end_time}\n"
            f"Reason: {self.reason}\n"
            f"Status: {self.status}"
        )

    def cancel_appointment(self):
        if self.status in ("COMPLETED", "CANCELLED"):
            return False

        self.status = "CANCELLED"
        return True