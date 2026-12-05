

from fastapi import APIRouter

from src.integrations.integration_manager import IntegrationManager
from src.integrations.sync import DataSync

router = APIRouter(
    prefix="/integrations",
    tags=["Enterprise Integrations"]
)

manager = IntegrationManager()


@router.get("/salesforce/customers")
def get_salesforce_customers():
    return manager.get_salesforce_customers()


@router.get("/hubspot/contacts")
def get_hubspot_contacts():
    return manager.get_hubspot_contacts()


@router.get("/jira/issues")
def get_jira_issues():
    return manager.get_jira_issues()


@router.post("/sync")
def sync_customers():
    sync = DataSync()

    sync.sync_customers()

    return {
        "message": "Salesforce to HubSpot sync completed"
    }