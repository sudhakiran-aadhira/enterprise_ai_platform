from src.integrations.salesforce.connector import SalesforceConnector
from src.integrations.hubspot.connector import HubSpotConnector
from src.integrations.jira.connector import JiraConnector
from src.integrations.sync import DataSync


def test_salesforce():
    sf = SalesforceConnector()

    customers = sf.get_customers()

    assert len(customers) == 2

    customer = sf.create_customer(
        "Test User",
        "test@gmail.com",
        "Test Company"
    )

    assert customer["name"] == "Test User"


def test_hubspot():
    hubspot = HubSpotConnector()

    contacts = hubspot.get_contacts()

    assert len(contacts) == 2

    contact = hubspot.create_contact(
        "Test User",
        "test@gmail.com",
        "Test Company"
    )

    assert contact["email"] == "test@gmail.com"


def test_jira():
    jira = JiraConnector()

    issue = jira.create_issue(
        "Test Issue",
        "Testing Jira integration"
    )

    assert issue["title"] == "Test Issue"

    updated = jira.update_status(
        issue["id"],
        "Resolved"
    )

    assert updated["status"] == "Resolved"


def test_data_sync():
    sync = DataSync()

    sync.sync_customers()

    contacts = sync.hubspot.get_contacts()

    assert len(contacts) == 4

    # Run synchronization again
    sync.sync_customers()

    assert len(sync.hubspot.get_contacts()) == 4