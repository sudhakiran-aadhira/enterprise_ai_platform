


from src.integrations.hubspot.connector import HubSpotConnector


def test_get_all_contacts():
    hubspot = HubSpotConnector()

    contacts = hubspot.get_contacts()

    assert len(contacts) == 2
    assert contacts[0]["name"] == "Rahul"
    assert contacts[1]["name"] == "Priya"


def test_get_contact_success():
    hubspot = HubSpotConnector()

    contact = hubspot.get_contact(1)

    assert contact is not None
    assert contact["name"] == "Rahul"
    assert contact["email"] == "rahul@gmail.com"


def test_get_contact_not_found():
    hubspot = HubSpotConnector()

    contact = hubspot.get_contact(999)

    assert contact is None


def test_create_contact():
    hubspot = HubSpotConnector()

    contact = hubspot.create_contact(
        "Sudha",
        "sudha@gmail.com",
        "OpenAI Technologies"
    )

    assert contact["id"] == 3
    assert contact["name"] == "Sudha"
    assert contact["email"] == "sudha@gmail.com"
    assert len(hubspot.get_contacts()) == 3


def test_update_contact_success():
    hubspot = HubSpotConnector()

    contact = hubspot.update_contact(
        1,
        "rahul_new@gmail.com"
    )

    assert contact is not None
    assert contact["email"] == "rahul_new@gmail.com"


def test_update_contact_not_found():
    hubspot = HubSpotConnector()

    contact = hubspot.update_contact(
        999,
        "unknown@gmail.com"
    )

    assert contact is None


def test_create_contact_after_existing_contacts():
    hubspot = HubSpotConnector()

    hubspot.create_contact("A", "a@gmail.com", "Company A")
    contact = hubspot.create_contact(
        "B", "b@gmail.com", "Company B"
    )

    assert contact["id"] == 4
    assert len(hubspot.get_contacts()) == 4

