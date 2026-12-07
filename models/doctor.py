from backend.models.staff import Staff


class Doctor(Staff):
    """Represents a doctor working at Royal Care Hospital."""

    def __init__(
        self,
        doctor_id,
        staff_id,
        user_id,
        first_name,
        last_name,
        license_number,
        specialization,
        consultation_fee=0.00,
        gender=None,
        phone_number=None,
        email=None,
        employment_status="ACTIVE"
    ):
        super().__init__(
            staff_id=staff_id,
            user_id=user_id,
            first_name=first_name,
            last_name=last_name,
            gender=gender,
            phone_number=phone_number,
            email=email,
            employment_status=employment_status
        )

        self.doctor_id = doctor_id
        self.license_number = license_number
        self.specialization = specialization
        self.consultation_fee = consultation_fee

    def display_information(self):
        return (
            f"Doctor ID: {self.doctor_id}\n"
            f"{super().display_information()}\n"
            f"License Number: {self.license_number}\n"
            f"Specialization: {self.specialization}\n"
            f"Consultation Fee: Le {self.consultation_fee:,.2f}"
        )