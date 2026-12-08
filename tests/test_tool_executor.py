


from src.agent.tools.executor import ToolExecutor


class FakeRegistry:
    def __init__(self, risk_level, result="Test result"):
        self.risk_level = risk_level
        self.result = result
        self.executed = False

    def get_tool(self, tool_name):
        if tool_name == "missing_tool":
            return None

        return {"risk_level": self.risk_level}

    def execute_tool(self, tool_name, *args, **kwargs):
        self.executed = True
        return self.result


def test_tool_not_found():
    executor = ToolExecutor(FakeRegistry("READ"))

    result = executor.execute("missing_tool")

    assert result["status"] == "ERROR"
    assert result["message"] == "Tool not found"


def test_read_tool_execution():
    registry = FakeRegistry("READ", "Customer details")
    executor = ToolExecutor(registry)

    result = executor.execute("get_customer")

    assert result["status"] == "SUCCESS"
    assert result["result"] == "Customer details"
    assert registry.executed is True


def test_read_tool_passes_arguments():
    registry = FakeRegistry("READ", {"id": 101})
    executor = ToolExecutor(registry)

    result = executor.execute("get_customer", 101, active=True)

    assert result["status"] == "SUCCESS"
    assert result["result"] == {"id": 101}
    assert registry.executed is True


def test_write_requires_notification():
    registry = FakeRegistry("WRITE")
    executor = ToolExecutor(registry)

    result = executor.execute("create_ticket")

    assert result["status"] == "NOTIFICATION_REQUIRED"
    assert registry.executed is False


def test_delete_requires_approval():
    executor = ToolExecutor(FakeRegistry("DELETE"))

    result = executor.execute("delete_customer")

    assert result["status"] == "APPROVAL_REQUIRED"
    assert "DELETE" in result["message"]


def test_send_requires_approval():
    executor = ToolExecutor(FakeRegistry("SEND"))

    result = executor.execute("send_email")

    assert result["status"] == "APPROVAL_REQUIRED"
    assert "SEND" in result["message"]


def test_invalid_risk_level():
    registry = FakeRegistry("UNKNOWN")
    executor = ToolExecutor(registry)

    result = executor.execute("unknown_tool")

    assert result["status"] == "ERROR"
    assert result["message"] == "Invalid risk level"
    assert registry.executed is False

