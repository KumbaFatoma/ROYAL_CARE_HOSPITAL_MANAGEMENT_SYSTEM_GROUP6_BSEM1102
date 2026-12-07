from datetime import datetime


class AuditLog:
    """Records important activities performed in Royal Care."""

    def __init__(
        self,
        audit_log_id,
        user_id,
        action,
        table_name,
        record_id,
        action_details=None,
        ip_address=None,
        action_timestamp=None
    ):
        self.audit_log_id = audit_log_id
        self.user_id = user_id
        self.action = action
        self.table_name = table_name
        self.record_id = record_id
        self.action_details = action_details
        self.ip_address = ip_address
        self.action_timestamp = action_timestamp or datetime.now()

    def display_information(self):
        return (
            f"Audit Log ID: {self.audit_log_id}\n"
            f"User ID: {self.user_id}\n"
            f"Action: {self.action}\n"
            f"Table Name: {self.table_name}\n"
            f"Record ID: {self.record_id}\n"
            f"Details: {self.action_details}\n"
            f"IP Address: {self.ip_address}\n"
            f"Timestamp: {self.action_timestamp}"
        )