


class ToolExecutor:

    def __init__(self, registry):
        self.registry = registry

    def execute(self, tool_name, *args, **kwargs):

        tool = self.registry.get_tool(tool_name)

        if tool is None:
            return {
                "status": "ERROR",
                "message": "Tool not found"
            }

        risk = tool["risk_level"]

        # READ tools execute automatically
        if risk == "READ":

            result = self.registry.execute_tool(
                tool_name, *args, **kwargs
            )

            return {
                "status": "SUCCESS",
                "message": "READ tool executed",
                "result": result
            }

        # WRITE tools notify user
        elif risk == "WRITE":

            return {
                "status": "NOTIFICATION_REQUIRED",
                "message": "User notification required before WRITE operation"
            }

        # DELETE and SEND require approval
        elif risk in ["DELETE", "SEND"]:

            return {
                "status": "APPROVAL_REQUIRED",
                "message": f"Human approval required for {risk}"
            }

        else:

            return {
                "status": "ERROR",
                "message": "Invalid risk level"
            }


if __name__ == "__main__":

    from src.agent.tools.registry import (
        ToolRegistry,
        get_customer,
        create_ticket
    )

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

    executor = ToolExecutor(registry)

    print("\nREAD EXECUTION")
    print(executor.execute("get_customer"))

    print("\nWRITE EXECUTION")
    print(executor.execute("create_ticket"))

