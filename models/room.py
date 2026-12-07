class Room:
    """Represents a hospital room."""

    VALID_STATUSES = ("AVAILABLE", "OCCUPIED", "MAINTENANCE")

    def __init__(
        self,
        room_id,
        room_number,
        room_type,
        floor_number=None,
        daily_rate=0.00,
        room_status="AVAILABLE",
        description=None
    ):
        if room_status not in self.VALID_STATUSES:
            raise ValueError("Invalid room status.")

        if daily_rate < 0:
            raise ValueError("Daily rate cannot be negative.")

        self.room_id = room_id
        self.room_number = room_number
        self.room_type = room_type
        self.floor_number = floor_number
        self.daily_rate = daily_rate
        self.room_status = room_status
        self.description = description

    def is_available(self):
        return self.room_status == "AVAILABLE"

    def update_status(self, new_status):
        if new_status not in self.VALID_STATUSES:
            raise ValueError("Invalid room status.")

        self.room_status = new_status

    def display_information(self):
        return (
            f"Room ID: {self.room_id}\n"
            f"Room Number: {self.room_number}\n"
            f"Room Type: {self.room_type}\n"
            f"Floor: {self.floor_number}\n"
            f"Daily Rate: Le {self.daily_rate:,.2f}\n"
            f"Status: {self.room_status}\n"
            f"Description: {self.description}"
        )