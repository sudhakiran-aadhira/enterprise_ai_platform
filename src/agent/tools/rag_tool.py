
from src.rag.rag_engine import RAGEngine


def register_rag_tool(registry):

    rag = RAGEngine()

    rag.load_documents()

    def search_company_documents(question):
        return rag.search(question)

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

    print("\nREGISTERED TOOLS")
    print(registry.list_tools())

    print("\nRAG SEARCH RESULT")

    result = registry.execute_tool(
        "search_company_documents",
        "How many annual leave days are available?"
    )

    print(result)


