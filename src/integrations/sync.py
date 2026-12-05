from src.integrations.salesforce.connector import SalesforceConnector
from src.integrations.hubspot.connector import HubSpotConnector


class DataSync:

    def __init__(self):
        self.salesforce = SalesforceConnector()
        self.hubspot = HubSpotConnector()

    def sync_customers(self):

        customers = self.salesforce.get_customers()
        contacts = self.hubspot.get_contacts()

        created = 0
        skipped = 0

        for customer in customers:

            email = customer["email"]

            existing = next(
                (
                    contact for contact in contacts
                    if contact["email"] == email
                ),
                None
            )

            if existing:
                skipped += 1
                print("Already exists:", email)

            else:
                self.hubspot.create_contact(
                    customer["name"],
                    email,
                    customer["company"]
                )

                created += 1
                print("Contact created:", email)

        print("\nSYNC SUMMARY")
        print("Created:", created)
        print("Skipped:", skipped)
        print("Total HubSpot Contacts:", len(contacts))


if __name__ == "__main__":

    sync = DataSync()

    sync.sync_customers()

