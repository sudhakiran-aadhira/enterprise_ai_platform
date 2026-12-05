
from src.integrations.integration_manager import IntegrationManager


def register_integration_tools(registry):
    manager = IntegrationManager()

    # Salesforce - READ
    registry.register_tool(
        "get_salesforce_customers",
        manager.get_salesforce_customers,
        "READ"
    )

    # HubSpot - READ
    registry.register_tool(
        "get_hubspot_contacts",
        manager.get_hubspot_contacts,
        "READ"
    )

    # Jira - READ
    registry.register_tool(
        "get_jira_issues",
        manager.get_jira_issues,
        "READ"
    )

    return registry


if __name__ == "__main__":

    from src.agent.tools.registry import ToolRegistry

    registry = ToolRegistry()

    register_integration_tools(registry)

    print("\nREGISTERED INTEGRATION TOOLS")
    print(registry.list_tools())

    print("\nSALESFORCE CUSTOMERS")
    print(registry.execute_tool("get_salesforce_customers"))

    print("\nHUBSPOT CONTACTS")
    print(registry.execute_tool("get_hubspot_contacts"))

    print("\nJIRA ISSUES")
    print(registry.execute_tool("get_jira_issues"))