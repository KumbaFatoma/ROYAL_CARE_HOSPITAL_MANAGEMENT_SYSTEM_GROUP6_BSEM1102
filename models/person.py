class Person:
    """Base class representing a person in the Royal Care system."""

    def __init__(self, first_name, last_name, phone_number=None, email=None):
        self.first_name = first_name
        self.last_name = last_name
        self.phone_number = phone_number
        self.email = email

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def display_information(self):
        return (
            f"Name: {self.full_name}\n"
            f"Phone: {self.phone_number}\n"
            f"Email: {self.email}"
        )