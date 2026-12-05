


import json

from src.agent.agent_workflow import AgentWorkflow
from src.agent.approval.approval_manager import ApprovalManager
from src.agent.audit.audit_logger import AuditLogger
from src.agent.security.guards import SecurityGuard


class SecureAgentWorkflow:

    def __init__(self):
        self.agent = AgentWorkflow()
        self.approval_manager = ApprovalManager()
        self.audit_logger = AuditLogger()
        self.security = SecurityGuard()

        self.agent.registry.register_tool(
            "send_notification",
            self.send_notification,
            "SEND"
        )

    def send_notification(self, message):
        return {
            "message": "Notification sent",
            "details": message
        }

    def mask_result(self, value):
        if isinstance(value, dict):
            return {
                key: self.mask_result(item)
                for key, item in value.items()
            }

        if isinstance(value, list):
            return [self.mask_result(item) for item in value]

        if isinstance(value, str):
            return self.security.mask_sensitive_data(value)

        if isinstance(value, int) and not isinstance(value, bool):
            digits = str(abs(value))
            if len(digits) in (12, 16):
                return "[NUMBER MASKED]"

        return value

    def run(self, tool_name, *args):
        tool = self.agent.registry.get_tool(tool_name)

        if tool is None:
            return {
                "status": "ERROR",
                "message": "Tool not found"
            }

        risk = tool["risk_level"]

        # Validate input
        for arg in args:
            if isinstance(arg, str):
                if not self.security.validate_input(arg):
                    self.audit_logger.log_action(
                        tool_name,
                        risk,
                        "BLOCKED",
                        "Unsafe input detected"
                    )

                    return {
                        "status": "BLOCKED",
                        "message": "Unsafe input detected"
                    }

        # Execute tool
        result = self.agent.executor.execute(
            tool_name,
            *args
        )

        status = result["status"]

        # Request approval for DELETE and SEND
        if status == "APPROVAL_REQUIRED":
            approval_id = self.approval_manager.request_approval(
                tool_name,
                str(args)
            )

            result["approval_id"] = approval_id

        # Mask sensitive data before returning successful results
        if status == "SUCCESS":
            safe_result = self.mask_result(result.get("result"))

            safe_text = json.dumps(safe_result)

            if self.security.validate_output(safe_text):
                result["result"] = safe_result
            else:
                result = {
                    "status": "BLOCKED",
                    "message": "Output validation failed"
                }

                status = "BLOCKED"

        # Record activity
        self.audit_logger.log_action(
            tool_name,
            risk,
            status,
            str(result)
        )

        return result

    def show_pending_approvals(self):
        return self.approval_manager.get_pending_requests()

    def approve(self, approval_id, decision):
        result = self.approval_manager.approve_request(
            approval_id,
            decision
        )

        self.audit_logger.log_action(
            "approval_request",
            "APPROVAL",
            result.get("status", "ERROR"),
            str(result)
        )

        return result


if __name__ == "__main__":
    agent = SecureAgentWorkflow()

    print("\n1. READ TOOL")
    print(agent.run(
        "search_company_documents",
        "How many annual leave days are available?"
    ))

    print("\n2. WRITE TOOL")
    print(agent.run(
        "create_ticket",
        "Customer issue"
    ))

    print("\n3. SEND TOOL")
    print(agent.run(
        "send_notification",
        "Shipment delayed"
    ))

    print("\n4. PENDING APPROVALS")
    print(agent.show_pending_approvals())

    print("\n5. APPROVE REQUEST 1")
    print(agent.approve(1, "APPROVED"))

    print("\n6. AUDIT LOG")
    for record in agent.audit_logger.get_logs():
        print(record)