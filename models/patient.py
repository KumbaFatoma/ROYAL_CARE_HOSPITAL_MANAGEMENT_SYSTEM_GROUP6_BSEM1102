from backend.models.person import Person


class Patient(Person):
    """Represents a patient registered in Royal Care Hospital."""

    def __init__(
        self,
        patient_id,
        first_name,
        last_name,
        date_of_birth=None,
        gender=None,
        phone_number=None,
        email=None,
        address=None,
        blood_group=None
    ):
        super().__init__(
            first_name,
            last_name,
            phone_number,
            email
        )

        self.patient_id = patient_id
        self.date_of_birth = date_of_birth
        self.gender = gender
        self.address = address
        self.blood_group = blood_group

    def display_information(self):
        return (
            f"Patient ID: {self.patient_id}\n"
            f"{super().display_information()}\n"
            f"Date of Birth: {self.date_of_birth}\n"
            f"Gender: {self.gender}\n"
            f"Address: {self.address}\n"
            f"Blood Group: {self.blood_group}"
        )