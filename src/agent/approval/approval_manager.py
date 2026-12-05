


class ApprovalManager:

    def __init__(self):
        self.pending_approvals = {}

    # Request approval
    def request_approval(self, action, details):

        approval_id = len(self.pending_approvals) + 1

        self.pending_approvals[approval_id] = {
            "action": action,
            "details": details,
            "status": "PENDING"
        }

        print(f"Approval requested: {approval_id}")

        return approval_id

    # Approve or reject
    def approve_request(self, approval_id, decision):

        request = self.pending_approvals.get(approval_id)

        if request is None:
            return {
                "error": "Approval request not found"
            }

        if request["status"] != "PENDING":
            return {
                "error": "Request already processed"
            }

        if decision not in ["APPROVED", "REJECTED"]:
            return {
                "error": "Invalid decision"
            }

        request["status"] = decision

        return {
            "approval_id": approval_id,
            "status": decision,
            "action": request["action"]
        }

    # Display pending requests
    def get_pending_requests(self):

        return {
            approval_id: request
            for approval_id, request in self.pending_approvals.items()
            if request["status"] == "PENDING"
        }


if __name__ == "__main__":

    manager = ApprovalManager()

    print("\nREQUEST APPROVAL")

    approval_id = manager.request_approval(
        "DELETE_CUSTOMER",
        "Delete customer ID 101"
    )

    print("\nPENDING REQUESTS")
    print(manager.get_pending_requests())

    print("\nAPPROVE REQUEST")

    print(
        manager.approve_request(
            approval_id,
            "APPROVED"
        )
    )

    print("\nPENDING REQUESTS AFTER APPROVAL")
    print(manager.get_pending_requests())

