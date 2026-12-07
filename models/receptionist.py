from backend.models.staff import Staff


class Receptionist(Staff):
    """Represents a receptionist at Royal Care Hospital."""

    def __init__(
        self,
        receptionist_id,
        staff_id,
        user_id,
        first_name,
        last_name,
        employee_number,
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

        self.receptionist_id = receptionist_id
        self.employee_number = employee_number

    def display_information(self):
        return (
            f"Receptionist ID: {self.receptionist_id}\n"
            f"{super().display_information()}\n"
            f"Employee Number: {self.employee_number}"
        )