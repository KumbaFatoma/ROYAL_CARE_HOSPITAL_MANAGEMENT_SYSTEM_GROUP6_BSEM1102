from datetime import datetime


class UserDepartment:
    """Represents a department assigned to a system user."""

    def __init__(
        self,
        user_id,
        department_id,
        assigned_at=None
    ):
        self.user_id = user_id
        self.department_id = department_id
        self.assigned_at = assigned_at or datetime.now()

    def display_information(self):
        return (
            f"User ID: {self.user_id}\n"
            f"Department ID: {self.department_id}\n"
            f"Assigned At: {self.assigned_at}"
        )