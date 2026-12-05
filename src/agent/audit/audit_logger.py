




import json
from datetime import datetime, timezone
from pathlib import Path


class AuditLogger:

    def __init__(self):
        self.log_file = Path("logs/agent_audit.json")

        self.log_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

    # Record agent activity
    def log_action(
        self,
        tool_name,
        risk_level,
        status,
        details
    ):

        record = {
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat(),
            "tool_name": tool_name,
            "risk_level": risk_level,
            "status": status,
            "details": details
        }

        with open(
            self.log_file,
            "a",
            encoding="utf-8"
        ) as file:

            file.write(
                json.dumps(record) + "\n"
            )

        print("Audit log saved successfully!")

    # Read audit logs
    def get_logs(self):

        if not self.log_file.exists():
            return []

        records = []

        with open(
            self.log_file,
            "r",
            encoding="utf-8"
        ) as file:

            for line in file:
                records.append(json.loads(line))

        return records


if __name__ == "__main__":

    logger = AuditLogger()

    logger.log_action(
        "get_customer",
        "READ",
        "SUCCESS",
        "Customer details retrieved"
    )

    logger.log_action(
        "delete_customer",
        "DELETE",
        "APPROVAL_REQUIRED",
        "Waiting for human approval"
    )

    print("\nAUDIT LOG RECORDS")

    for record in logger.get_logs():
        print(record)

