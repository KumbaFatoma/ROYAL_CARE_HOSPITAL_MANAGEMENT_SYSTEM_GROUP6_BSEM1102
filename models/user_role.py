from datetime import datetime


class UserRole:
    """Represents a role assigned to a system user."""

    def __init__(
        self,
        user_id,
        role_id,
        assigned_at=None,
        assigned_by=None
    ):
        self.user_id = user_id
        self.role_id = role_id
        self.assigned_at = assigned_at or datetime.now()
        self.assigned_by = assigned_by

    def display_information(self):
        return (
            f"User ID: {self.user_id}\n"
            f"Role ID: {self.role_id}\n"
            f"Assigned At: {self.assigned_at}\n"
            f"Assigned By: {self.assigned_by}"
        )