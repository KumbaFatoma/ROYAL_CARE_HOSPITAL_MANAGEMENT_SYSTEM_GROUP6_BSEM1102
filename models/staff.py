from backend.models.person import Person


class Staff(Person):
    """Base class representing hospital employees."""

    def __init__(
        self,
        staff_id,
        user_id,
        first_name,
        last_name,
        gender=None,
        phone_number=None,
        email=None,
        employment_status="ACTIVE"
    ):
        super().__init__(
            first_name,
            last_name,
            phone_number,
            email
        )

        self.staff_id = staff_id
        self.user_id = user_id
        self.gender = gender
        self.employment_status = employment_status

    def display_information(self):
        return (
            f"Staff ID: {self.staff_id}\n"
            f"User ID: {self.user_id}\n"
            f"{super().display_information()}\n"
            f"Gender: {self.gender}\n"
            f"Employment Status: {self.employment_status}"
        )