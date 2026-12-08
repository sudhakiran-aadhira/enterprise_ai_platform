

from src.agent.tools.rag_tool import register_rag_tool
from src.rag.rag_engine import RAGEngine


class FakeRegistry:

    def __init__(self):
        self.tools = {}

    def register_tool(self, name, function, risk_level):
        self.tools[name] = {
            "function": function,
            "risk_level": risk_level
        }


def test_register_rag_tool(monkeypatch):

    monkeypatch.setattr(
        RAGEngine,
        "search",
        lambda self, question, tenant_id=1: "Test answer"
    )

    registry = FakeRegistry()

    result = register_rag_tool(registry)

    assert result is registry
    assert "search_company_documents" in registry.tools
    assert registry.tools["search_company_documents"]["risk_level"] == "READ"


def test_rag_search_default_tenant(monkeypatch):

    calls = []

    def fake_search(self, question, tenant_id=1):
        calls.append((question, tenant_id))
        return "Test answer"

    monkeypatch.setattr(RAGEngine, "search", fake_search)

    registry = FakeRegistry()
    register_rag_tool(registry)

    result = registry.tools["search_company_documents"]["function"](
        "How many annual leave days are available?"
    )

    assert result == "Test answer"
    assert calls == [
        ("How many annual leave days are available?", 1)
    ]


def test_rag_search_custom_tenant(monkeypatch):

    calls = []

    def fake_search(self, question, tenant_id=1):
        calls.append((question, tenant_id))
        return "Tenant specific answer"

    monkeypatch.setattr(RAGEngine, "search", fake_search)

    registry = FakeRegistry()
    register_rag_tool(registry)

    result = registry.tools["search_company_documents"]["function"](
        "Show company policy",
        tenant_id=2
    )

    assert result == "Tenant specific answer"
    assert calls == [("Show company policy", 2)]

