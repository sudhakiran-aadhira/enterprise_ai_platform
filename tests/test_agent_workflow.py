


from src.agent import agent_workflow


class FakeRegistry:
    def __init__(self):
        self.tools = {}

    def register_tool(self, name, function, permission):
        self.tools[name] = {
            "function": function,
            "permission": permission
        }


class FakeExecutor:
    def __init__(self, registry):
        self.registry = registry
        self.last_call = None

    def execute(self, tool_name, *args):
        self.last_call = (tool_name, args)
        return {
            "tool": tool_name,
            "args": args,
            "status": "success"
        }


def test_agent_initialization_registers_tools(monkeypatch):
    monkeypatch.setattr(agent_workflow, "ToolRegistry", FakeRegistry)
    monkeypatch.setattr(agent_workflow, "ToolExecutor", FakeExecutor)

    def fake_integration_tools(registry):
        registry.register_tool("get_salesforce_customers", lambda: [], "READ")
        registry.register_tool("get_hubspot_contacts", lambda: [], "READ")
        registry.register_tool("get_jira_issues", lambda: [], "READ")

    def fake_rag_tool(registry):
        registry.register_tool("search_company_documents", lambda question: question, "READ")

    monkeypatch.setattr(
        agent_workflow,
        "register_integration_tools",
        fake_integration_tools
    )
    monkeypatch.setattr(
        agent_workflow,
        "register_rag_tool",
        fake_rag_tool
    )

    agent = agent_workflow.AgentWorkflow()

    assert "get_salesforce_customers" in agent.registry.tools
    assert "get_hubspot_contacts" in agent.registry.tools
    assert "get_jira_issues" in agent.registry.tools
    assert "search_company_documents" in agent.registry.tools
    assert "create_ticket" in agent.registry.tools
    assert agent.registry.tools["create_ticket"]["permission"] == "WRITE"


def test_create_ticket_success():
    agent = agent_workflow.AgentWorkflow.__new__(
        agent_workflow.AgentWorkflow
    )

    result = agent.create_ticket("Customer issue")

    assert result["message"] == "Ticket created successfully"
    assert result["title"] == "Customer issue"


def test_run_delegates_to_executor(monkeypatch):
    monkeypatch.setattr(agent_workflow, "ToolRegistry", FakeRegistry)
    monkeypatch.setattr(agent_workflow, "ToolExecutor", FakeExecutor)

    monkeypatch.setattr(
        agent_workflow,
        "register_integration_tools",
        lambda registry: None
    )
    monkeypatch.setattr(
        agent_workflow,
        "register_rag_tool",
        lambda registry: None
    )

    agent = agent_workflow.AgentWorkflow()

    result = agent.run("create_ticket", "Test issue")

    assert result["tool"] == "create_ticket"
    assert result["args"] == ("Test issue",)
    assert result["status"] == "success"
    assert agent.executor.last_call == ("create_ticket", ("Test issue",))