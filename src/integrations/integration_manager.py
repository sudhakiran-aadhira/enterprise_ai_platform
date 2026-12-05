
from src.integrations.salesforce.connector import SalesforceConnector
from src.integrations.hubspot.connector import HubSpotConnector
from src.integrations.jira.connector import JiraConnector


class IntegrationManager:

    def __init__(self):
        self.salesforce = SalesforceConnector()
        self.hubspot = HubSpotConnector()
        self.jira = JiraConnector()

    # Salesforce
    def get_salesforce_customers(self):
        return self.salesforce.get_customers()

    # HubSpot
    def get_hubspot_contacts(self):
        return self.hubspot.get_contacts()

    # Jira
    def get_jira_issues(self):
        return self.jira.get_issues()


if __name__ == "__main__":

    manager = IntegrationManager()

    print("\nSALESFORCE CUSTOMERS")
    print(manager.get_salesforce_customers())

    print("\nHUBSPOT CONTACTS")
    print(manager.get_hubspot_contacts())

    print("\nJIRA ISSUES")
    print(manager.get_jira_issues())