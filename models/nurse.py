from backend.models.staff import Staff


class Nurse(Staff):
    """Represents a nurse working at Royal Care Hospital."""

    def __init__(
        self,
        nurse_id,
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

        self.nurse_id = nurse_id
        self.license_number = license_number
        self.qualification = qualification

    def display_information(self):
        return (
            f"Nurse ID: {self.nurse_id}\n"
            f"{super().display_information()}\n"
            f"License Number: {self.license_number}\n"
            f"Qualification: {self.qualification}"
        )