


from src.agent.agent_workflow import AgentWorkflow


def test_agent_workflow_initialization():
    agent = AgentWorkflow()

    assert agent.registry is not None
    assert agent.executor is not None


def test_create_ticket_directly():
    agent = AgentWorkflow()

    result = agent.create_ticket("Customer issue")

    assert result["message"] == "Ticket created successfully"
    assert result["title"] == "Customer issue"


def test_run_create_ticket_requires_notification():
    agent = AgentWorkflow()

    result = agent.run("create_ticket", "Test ticket")

    assert "User notification required" in result["message"]


def test_registered_tools():
    agent = AgentWorkflow()

    tools = agent.registry.list_tools()

    assert tools is not None
    assert len(tools) >= 1


def test_run_unknown_tool():
    agent = AgentWorkflow()

    result = agent.run("unknown_tool")

    assert result is not None


def test_run_create_ticket_with_different_title():
    agent = AgentWorkflow()

    result = agent.run("create_ticket", "Login problem")

    assert "User notification required" in result["message"]