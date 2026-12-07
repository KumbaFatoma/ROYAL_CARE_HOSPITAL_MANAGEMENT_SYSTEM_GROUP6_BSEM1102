class MedicalRecord:
    """Represents a patient's medical record."""

    def __init__(
        self,
        medical_record_id,
        patient_id,
        doctor_id,
        visit_date,
        complaint=None,
        symptoms=None,
        diagnosis=None,
        examination=None,
        treatment_plan=None,
        notes=None,
        status="DRAFT"
    ):
        self.medical_record_id = medical_record_id
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.visit_date = visit_date
        self.complaint = complaint
        self.symptoms = symptoms
        self.diagnosis = diagnosis
        self.examination = examination
        self.treatment_plan = treatment_plan
        self.notes = notes
        self.status = status

    def display_information(self):
        return (
            f"Medical Record ID: {self.medical_record_id}\n"
            f"Patient ID: {self.patient_id}\n"
            f"Doctor ID: {self.doctor_id}\n"
            f"Visit Date: {self.visit_date}\n"
            f"Complaint: {self.complaint}\n"
            f"Symptoms: {self.symptoms}\n"
            f"Diagnosis: {self.diagnosis}\n"
            f"Examination: {self.examination}\n"
            f"Treatment Plan: {self.treatment_plan}\n"
            f"Notes: {self.notes}\n"
            f"Status: {self.status}"
        )

    def finalize_record(self):
        if self.status == "FINALIZED":
            return False

        self.status = "FINALIZED"
        return True