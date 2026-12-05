
class HubSpotConnector:

    def __init__(self):
        self.contacts = [
            {
                "id": 1,
                "name": "Rahul",
                "email": "rahul@gmail.com",
                "company": "Tech Solutions"
            },
            {
                "id": 2,
                "name": "Priya",
                "email": "priya@gmail.com",
                "company": "ABC Company"
            }
        ]

    # Get all contacts
    def get_contacts(self):
        return self.contacts

    # Get contact by ID
    def get_contact(self, contact_id):
        for contact in self.contacts:
            if contact["id"] == contact_id:
                return contact

        return None

    # Create contact
    def create_contact(self, name, email, company):
        contact = {
            "id": max(
                [c["id"] for c in self.contacts],
                default=0
            ) + 1,
            "name": name,
            "email": email,
            "company": company
        }

        self.contacts.append(contact)

        return contact

    # Update contact
    def update_contact(self, contact_id, email):
        contact = self.get_contact(contact_id)

        if contact:
            contact["email"] = email
            return contact

        return None


if __name__ == "__main__":

    hubspot = HubSpotConnector()

    print("ALL CONTACTS")
    print(hubspot.get_contacts())

    print("\nGET CONTACT")
    print(hubspot.get_contact(1))

    print("\nCREATE CONTACT")
    print(hubspot.create_contact(
        "Sudha",
        "sudha@gmail.com",
        "OpenAI Technologies"
    ))

    print("\nUPDATE CONTACT")
    print(hubspot.update_contact(
        1,
        "rahul_new@gmail.com"
    ))




