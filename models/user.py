from datetime import datetime


class User:
    """Represents a user account in Royal Care Hospital."""

    VALID_STATUSES = ("ACTIVE", "INACTIVE", "LOCKED")

    def __init__(
        self,
        user_id,
        username,
        password_hash,
        email,
        account_status="ACTIVE",
        created_at=None,
        last_login=None
    ):
        if account_status not in self.VALID_STATUSES:
            raise ValueError("Invalid account status.")

        self.user_id = user_id
        self.username = username
        self.password_hash = password_hash
        self.email = email
        self.account_status = account_status
        self.created_at = created_at or datetime.now()
        self.last_login = last_login

    def is_active(self):
        return self.account_status == "ACTIVE"

    def update_status(self, new_status):
        if new_status not in self.VALID_STATUSES:
            raise ValueError("Invalid account status.")

        self.account_status = new_status

    def display_information(self):
        return (
            f"User ID: {self.user_id}\n"
            f"Username: {self.username}\n"
            f"Email: {self.email}\n"
            f"Account Status: {self.account_status}\n"
            f"Created At: {self.created_at}\n"
            f"Last Login: {self.last_login}"
        )