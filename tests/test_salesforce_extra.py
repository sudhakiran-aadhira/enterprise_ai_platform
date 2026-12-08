


from src.integrations.salesforce.connector import SalesforceConnector


def test_salesforce_create_and_update_customer():
    sf = SalesforceConnector()

    customer = sf.create_customer(
        "Test User",
        "test@gmail.com",
        "Test Company"
    )

    assert customer["id"] == 3

    updated = sf.update_customer(
        customer["id"],
        "updated@gmail.com"
    )

    assert updated["email"] == "updated@gmail.com"


def test_salesforce_update_missing_customer():
    sf = SalesforceConnector()

    result = sf.update_customer(999, "missing@gmail.com")

    assert result is None


def test_salesforce_get_missing_customer():
    sf = SalesforceConnector()

    assert sf.get_customer(999) is None