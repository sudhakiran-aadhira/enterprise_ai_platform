


import json
import pytest

from src.agent.audit.audit_logger import AuditLogger


@pytest.fixture
def logger(tmp_path):
    audit_logger = AuditLogger()
    audit_logger.log_file = tmp_path / "agent_audit.json"
    return audit_logger


def test_log_file_creation(tmp_path):
    audit_logger = AuditLogger()
    audit_logger.log_file = tmp_path / "logs" / "agent_audit.json"

    audit_logger.log_file.parent.mkdir(parents=True, exist_ok=True)

    assert audit_logger.log_file.parent.exists()


def test_log_action(logger):
    logger.log_action(
        "get_customer",
        "READ",
        "SUCCESS",
        "Customer details retrieved"
    )

    assert logger.log_file.exists()

    with open(logger.log_file, "r", encoding="utf-8") as file:
        record = json.loads(file.readline())

    assert record["tool_name"] == "get_customer"
    assert record["risk_level"] == "READ"
    assert record["status"] == "SUCCESS"
    assert record["details"] == "Customer details retrieved"
    assert "timestamp" in record


def test_get_logs(logger):
    logger.log_action(
        "get_customer",
        "READ",
        "SUCCESS",
        "Customer retrieved"
    )

    logger.log_action(
        "delete_customer",
        "DELETE",
        "APPROVAL_REQUIRED",
        "Waiting for approval"
    )

    records = logger.get_logs()

    assert len(records) == 2
    assert records[0]["tool_name"] == "get_customer"
    assert records[1]["tool_name"] == "delete_customer"


def test_get_logs_when_file_missing(logger):
    assert logger.get_logs() == []


def test_multiple_log_actions_append(logger):
    logger.log_action("tool_one", "READ", "SUCCESS", "First action")
    logger.log_action("tool_two", "WRITE", "SUCCESS", "Second action")

    records = logger.get_logs()

    assert len(records) == 2
    assert records[0]["tool_name"] == "tool_one"
    assert records[1]["tool_name"] == "tool_two"

