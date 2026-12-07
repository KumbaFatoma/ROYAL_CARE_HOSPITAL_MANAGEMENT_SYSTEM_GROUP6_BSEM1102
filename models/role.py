class Role:
    """Represents an access role in Royal Care Hospital."""

    def __init__(self, role_id, role_name, description=None):
        self.role_id = role_id
        self.role_name = role_name
        self.description = description

    def display_information(self):
        return (
            f"Role ID: {self.role_id}\n"
            f"Role Name: {self.role_name}\n"
            f"Description: {self.description}"
        )

    def rename_role(self, new_role_name):
        if not new_role_name or not new_role_name.strip():
            raise ValueError("Role name cannot be empty.")

        self.role_name = new_role_name.strip()