

from src.rag.rag_engine import RAGEngine


def register_rag_tool(registry):

    rag = RAGEngine()

    def search_company_documents(question, tenant_id=1):
        return rag.search(
            question,
            tenant_id=tenant_id
        )

    registry.register_tool(
        "search_company_documents",
        search_company_documents,
        "READ"
    )

    return registry


if __name__ == "__main__":

    from src.agent.tools.registry import ToolRegistry

    registry = ToolRegistry()

    register_rag_tool(registry)

    print("REGISTERED TOOLS")
    print(registry.list_tools())

    print("\nRAG SEARCH RESULT")

    result = registry.execute_tool(
        "search_company_documents",
        "How many annual leave days are available?",
        1
    )

    print(result)

