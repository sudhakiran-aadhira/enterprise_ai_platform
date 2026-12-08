
class ToolRegistry:

    def __init__(self):
        self.tools = {}

    # Register a tool
    def register_tool(self, name, function, risk_level):

        self.tools[name] = {
            "function": function,
            "risk_level": risk_level
        }

        print(f"Tool registered: {name}")

    # Get tool details
    def get_tool(self, name):

        return self.tools.get(name)

    # Display all tools
    def list_tools(self):

        return list(self.tools.keys())

    # Execute tool
    def execute_tool(self, tool_name, *args, **kwargs):

        tool = self.get_tool(tool_name)

        if tool is None:
            return {
                "error": "Tool not found"
            }

        function = tool["function"]

        return function(*args, **kwargs)


# Sample tools

def get_customer():
    return {
        "customer": "John",
        "email": "john@gmail.com"
    }


def create_ticket():
    return {
        "message": "Ticket created successfully"
    }


# Testing

if __name__ == "__main__":

    registry = ToolRegistry()

    registry.register_tool(
        "get_customer",
        get_customer,
        "READ"
    )

    registry.register_tool(
        "create_ticket",
        create_ticket,
        "WRITE"
    )

    print("\nREGISTERED TOOLS")
    print(registry.list_tools())

    print("\nGET CUSTOMER")
    print(registry.execute_tool("get_customer"))

    print("\nCREATE TICKET")
    print(registry.execute_tool("create_ticket"))
