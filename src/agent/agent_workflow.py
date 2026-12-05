
from src.agent.tools.registry import ToolRegistry
from src.agent.tools.executor import ToolExecutor
from src.agent.tools.integration_tools import register_integration_tools
from src.agent.tools.rag_tool import register_rag_tool


class AgentWorkflow:

    def __init__(self):

        self.registry = ToolRegistry()

        # Register Salesforce, HubSpot and Jira
        register_integration_tools(self.registry)

        # Register RAG
        register_rag_tool(self.registry)

        # Register a sample WRITE tool
        self.registry.register_tool(
            "create_ticket",
            self.create_ticket,
            "WRITE"
        )

        # Create executor
        self.executor = ToolExecutor(self.registry)

    def create_ticket(self, title):

        return {
            "message": "Ticket created successfully",
            "title": title
        }

    def run(self, tool_name, *args):

        return self.executor.execute(
            tool_name,
            *args
        )


if __name__ == "__main__":

    agent = AgentWorkflow()

    print("\nALL REGISTERED AGENT TOOLS")
    print(agent.registry.list_tools())

    print("\n1. RAG DOCUMENT SEARCH")
    print(agent.run(
        "search_company_documents",
        "How many annual leave days are available?"
    ))

    print("\n2. SALESFORCE CUSTOMER SEARCH")
    print(agent.run("get_salesforce_customers"))

    print("\n3. HUBSPOT CONTACT SEARCH")
    print(agent.run("get_hubspot_contacts"))

    print("\n4. JIRA ISSUE SEARCH")
    print(agent.run("get_jira_issues"))

    print("\n5. CREATE TICKET")
    print(agent.run(
        "create_ticket",
        "Customer issue"
    ))

