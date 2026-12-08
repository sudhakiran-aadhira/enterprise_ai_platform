


from src.agent.tools.integration_tools import register_integration_tools


class FakeRegistry:

    def __init__(self):
        self.tools = {}

    def register_tool(self, name, function, risk_level):
        self.tools[name] = {
            "function": function,
            "risk_level": risk_level
        }


def test_register_integration_tools(monkeypatch):

    from src.integrations.integration_manager import IntegrationManager

    monkeypatch.setattr(
        IntegrationManager,
        "get_salesforce_customers",
        lambda self: ["Customer 1"]
    )

    monkeypatch.setattr(
        IntegrationManager,
        "get_hubspot_contacts",
        lambda self: ["Contact 1"]
    )

    monkeypatch.setattr(
        IntegrationManager,
        "get_jira_issues",
        lambda self: ["Issue 1"]
    )

    registry = FakeRegistry()
    result = register_integration_tools(registry)

    assert result is registry
    assert len(registry.tools) == 3

    assert "get_salesforce_customers" in registry.tools
    assert "get_hubspot_contacts" in registry.tools
    assert "get_jira_issues" in registry.tools

    for tool in registry.tools.values():
        assert tool["risk_level"] == "READ"


def test_salesforce_tool_execution(monkeypatch):

    from src.integrations.integration_manager import IntegrationManager

    monkeypatch.setattr(
        IntegrationManager,
        "get_salesforce_customers",
        lambda self: ["Customer 1"]
    )

    registry = FakeRegistry()
    register_integration_tools(registry)

    result = registry.tools["get_salesforce_customers"]["function"]()

    assert result == ["Customer 1"]


def test_hubspot_tool_execution(monkeypatch):

    from src.integrations.integration_manager import IntegrationManager

    monkeypatch.setattr(
        IntegrationManager,
        "get_hubspot_contacts",
        lambda self: ["Contact 1"]
    )

    registry = FakeRegistry()
    register_integration_tools(registry)

    result = registry.tools["get_hubspot_contacts"]["function"]()

    assert result == ["Contact 1"]


def test_jira_tool_execution(monkeypatch):

    from src.integrations.integration_manager import IntegrationManager

    monkeypatch.setattr(
        IntegrationManager,
        "get_jira_issues",
        lambda self: ["Issue 1"]
    )

    registry = FakeRegistry()
    register_integration_tools(registry)

    result = registry.tools["get_jira_issues"]["function"]()

    assert result == ["Issue 1"]

