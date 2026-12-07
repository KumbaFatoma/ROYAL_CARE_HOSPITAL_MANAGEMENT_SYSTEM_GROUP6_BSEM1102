from backend.generators.pdf_generator import PDFGenerator


class MedicalRecordPDF:
    """
    Creates professional medical record PDFs for Royal Care Hospital.
    """

    def __init__(self):
        self.pdf_generator = PDFGenerator()

    def generate(self, medical_record):
        """
        Generate a PDF from complete medical record information.
        """

        if not isinstance(medical_record, dict):
            raise ValueError("Medical record information must be a dictionary.")

        patient_name = (
            f"{medical_record['patient_first_name']} "
            f"{medical_record['patient_last_name']}"
        )

        doctor_name = (
            f"{medical_record['doctor_first_name']} "
            f"{medical_record['doctor_last_name']}"
        )

        sections = [
            {
                "heading": "PATIENT INFORMATION",
                "body": [
                    ["Field", "Details"],
                    ["Patient ID", medical_record["patient_id"]],
                    ["Full Name", patient_name],
                    ["Date of Birth", medical_record["patient_date_of_birth"]],
                    ["Gender", medical_record["patient_gender"]],
                    ["Phone", medical_record["patient_phone"]],
                    ["Email", medical_record["patient_email"] or "Not provided"],
                    ["Blood Group", medical_record["patient_blood_group"] or "Not recorded"]
                ]
            },
            {
                "heading": "ATTENDING DOCTOR",
                "body": [
                    ["Field", "Details"],
                    ["Doctor", doctor_name],
                    ["Specialization", medical_record["doctor_specialization"]],
                    ["License Number", medical_record["doctor_license_number"]]
                ]
            },
            {
                "heading": "VISIT INFORMATION",
                "body": [
                    ["Field", "Details"],
                    ["Medical Record ID", medical_record["medical_record_id"]],
                    ["Visit Date", medical_record["visit_date"]],
                    ["Appointment ID", medical_record["appointment_id"] or "N/A"],
                    ["Admission ID", medical_record["admission_id"] or "N/A"],
                    ["Record Status", medical_record["record_status"]]
                ]
            },
            {
                "heading": "CLINICAL INFORMATION",
                "body": [
                    ["Field", "Details"],
                    ["Chief Complaint", medical_record["chief_complaint"] or "Not recorded"],
                    ["Symptoms", medical_record["symptoms"] or "Not recorded"],
                    ["Diagnosis", medical_record["diagnosis"] or "Not recorded"],
                    ["Examination Notes", medical_record["examination_notes"] or "Not recorded"]
                ]
            },
            {
                "heading": "TREATMENT AND DOCTOR'S NOTES",
                "body": [
                    ["Field", "Details"],
                    ["Treatment Plan", medical_record["treatment_plan"] or "Not recorded"],
                    ["Doctor's Notes", medical_record["doctor_notes"] or "Not recorded"]
                ]
            }
        ]

        filename = (
            f"medical_record_{medical_record['medical_record_id']}.pdf"
        )

        return self.pdf_generator.generate_pdf(
            document_name=filename,
            title="PATIENT MEDICAL RECORD",
            sections=sections
        )