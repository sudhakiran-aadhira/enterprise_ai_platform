

from src.agent.tools.registry import (
    ToolRegistry,
    get_customer,
    create_ticket
)


def test_register_tool():
    registry = ToolRegistry()

    registry.register_tool("get_customer", get_customer, "READ")

    assert "get_customer" in registry.tools
    assert registry.tools["get_customer"]["risk_level"] == "READ"


def test_get_existing_tool():
    registry = ToolRegistry()
    registry.register_tool("get_customer", get_customer, "READ")

    tool = registry.get_tool("get_customer")

    assert tool is not None
    assert tool["function"] == get_customer


def test_get_missing_tool():
    registry = ToolRegistry()

    assert registry.get_tool("unknown_tool") is None


def test_list_tools():
    registry = ToolRegistry()
    registry.register_tool("get_customer", get_customer, "READ")
    registry.register_tool("create_ticket", create_ticket, "WRITE")

    assert registry.list_tools() == ["get_customer", "create_ticket"]


def test_execute_existing_tool():
    registry = ToolRegistry()
    registry.register_tool("get_customer", get_customer, "READ")

    result = registry.execute_tool("get_customer")

    assert result["customer"] == "John"
    assert result["email"] == "john@gmail.com"


def test_execute_missing_tool():
    registry = ToolRegistry()

    result = registry.execute_tool("unknown_tool")

    assert result == {"error": "Tool not found"}


def test_execute_tool_with_arguments():
    registry = ToolRegistry()

    def add_numbers(a, b):
        return a + b

    registry.register_tool("add", add_numbers, "READ")

    result = registry.execute_tool("add", 10, 20)

    assert result == 30


def test_execute_tool_with_keyword_arguments():
    registry = ToolRegistry()

    def greet(name):
        return f"Hello {name}"

    registry.register_tool("greet", greet, "READ")

    result = registry.execute_tool("greet", name="Sudha")

    assert result == "Hello Sudha"


def test_sample_create_ticket():
    registry = ToolRegistry()
    registry.register_tool("create_ticket", create_ticket, "WRITE")

    result = registry.execute_tool("create_ticket")

    assert result["message"] == "Ticket created successfully"

