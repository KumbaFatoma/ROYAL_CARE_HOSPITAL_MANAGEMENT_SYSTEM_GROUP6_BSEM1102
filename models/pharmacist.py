from backend.models.staff import Staff


class Pharmacist(Staff):
    """Represents a pharmacist at Royal Care Hospital."""

    def __init__(
        self,
        pharmacist_id,
        staff_id,
        user_id,
        first_name,
        last_name,
        license_number,
        qualification,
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

        self.pharmacist_id = pharmacist_id
        self.license_number = license_number
        self.qualification = qualification

    def display_information(self):
        return (
            f"Pharmacist ID: {self.pharmacist_id}\n"
            f"{super().display_information()}\n"
            f"License Number: {self.license_number}\n"
            f"Qualification: {self.qualification}"
        )