
from src.agent.secure_workflow import SecureAgentWorkflow


agent = SecureAgentWorkflow()

print("\n========== END-TO-END TESTS ==========")

# Test 1: RAG document search
print("\nTEST 1: COMPANY POLICY SEARCH")
print(agent.run(
    "search_company_documents",
    "How many annual leave days are available?"
))

# Test 2: Salesforce
print("\nTEST 2: SALESFORCE CUSTOMER SEARCH")
print(agent.run("get_salesforce_customers"))

# Test 3: HubSpot
print("\nTEST 3: HUBSPOT CONTACT SEARCH")
print(agent.run("get_hubspot_contacts"))

# Test 4: Jira
print("\nTEST 4: JIRA ISSUE SEARCH")
print(agent.run("get_jira_issues"))

# Test 5: Human approval
print("\nTEST 5: SEND APPROVAL")
result = agent.run(
    "send_notification",
    "Shipment delayed"
)
print(result)

approval_id = result.get("approval_id")

if approval_id:
    print("\nAPPROVING REQUEST")
    print(agent.approve(approval_id, "APPROVED"))

# Print audit trail
print("\n========== FINAL AUDIT TRAIL ==========")

for record in agent.audit_logger.get_logs():
    print(record)

print("\n========== TESTS COMPLETED ==========")

