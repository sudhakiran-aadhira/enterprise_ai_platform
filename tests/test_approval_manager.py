


from src.agent.approval.approval_manager import ApprovalManager


def test_request_approval():
    manager = ApprovalManager()

    approval_id = manager.request_approval(
        "DELETE_CUSTOMER",
        "Delete customer ID 101"
    )

    assert approval_id == 1
    assert manager.pending_approvals[1]["status"] == "PENDING"
    assert manager.pending_approvals[1]["action"] == "DELETE_CUSTOMER"


def test_approve_request():
    manager = ApprovalManager()
    approval_id = manager.request_approval("SEND_EMAIL", "Send email")

    result = manager.approve_request(approval_id, "APPROVED")

    assert result["status"] == "APPROVED"
    assert result["approval_id"] == approval_id
    assert result["action"] == "SEND_EMAIL"


def test_reject_request():
    manager = ApprovalManager()
    approval_id = manager.request_approval("DELETE_FILE", "Delete file")

    result = manager.approve_request(approval_id, "REJECTED")

    assert result["status"] == "REJECTED"


def test_approval_request_not_found():
    manager = ApprovalManager()

    result = manager.approve_request(99, "APPROVED")

    assert result == {"error": "Approval request not found"}


def test_already_processed_request():
    manager = ApprovalManager()
    approval_id = manager.request_approval("SEND_EMAIL", "Send email")

    manager.approve_request(approval_id, "APPROVED")
    result = manager.approve_request(approval_id, "REJECTED")

    assert result == {"error": "Request already processed"}


def test_invalid_decision():
    manager = ApprovalManager()
    approval_id = manager.request_approval("SEND_EMAIL", "Send email")

    result = manager.approve_request(approval_id, "MAYBE")

    assert result == {"error": "Invalid decision"}


def test_get_pending_requests():
    manager = ApprovalManager()

    first_id = manager.request_approval("SEND_EMAIL", "Send email")
    second_id = manager.request_approval("DELETE_FILE", "Delete file")

    manager.approve_request(first_id, "APPROVED")

    pending = manager.get_pending_requests()

    assert first_id not in pending
    assert second_id in pending
    assert pending[second_id]["status"] == "PENDING"


def test_empty_pending_requests():
    manager = ApprovalManager()

    assert manager.get_pending_requests() == {}

