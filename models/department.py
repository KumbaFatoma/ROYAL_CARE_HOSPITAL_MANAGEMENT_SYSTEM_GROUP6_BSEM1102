class Department:
    """Represents a department in Royal Care Hospital."""

    def __init__(
        self,
        department_id,
        department_name,
        description=None,
        location=None,
        contact_number=None
    ):
        self.department_id = department_id
        self.department_name = department_name
        self.description = description
        self.location = location
        self.contact_number = contact_number

    def display_information(self):
        return (
            f"Department ID: {self.department_id}\n"
            f"Department Name: {self.department_name}\n"
            f"Description: {self.description}\n"
            f"Location: {self.location}\n"
            f"Contact Number: {self.contact_number}"
        )

    def update_contact(self, contact_number):
        self.contact_number = contact_number