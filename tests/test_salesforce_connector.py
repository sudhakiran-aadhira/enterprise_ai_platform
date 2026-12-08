


from src.integrations.salesforce.connector import SalesforceConnector


def test_get_all_customers():
    sf = SalesforceConnector()

    customers = sf.get_customers()

    assert len(customers) == 2
    assert customers[0]["name"] == "John"
    assert customers[1]["name"] == "David"


def test_get_customer_success():
    sf = SalesforceConnector()

    customer = sf.get_customer(1)

    assert customer is not None
    assert customer["name"] == "John"
    assert customer["email"] == "john@gmail.com"


def test_get_customer_not_found():
    sf = SalesforceConnector()

    customer = sf.get_customer(100)

    assert customer is None


def test_create_customer():
    sf = SalesforceConnector()

    customer = sf.create_customer(
        "Sudha",
        "sudha@gmail.com",
        "OpenAI Technologies"
    )

    assert customer["id"] == 3
    assert customer["name"] == "Sudha"
    assert customer["email"] == "sudha@gmail.com"
    assert len(sf.get_customers()) == 3


def test_update_customer_success():
    sf = SalesforceConnector()

    customer = sf.update_customer(
        1,
        "john_new@gmail.com"
    )

    assert customer is not None
    assert customer["email"] == "john_new@gmail.com"


def test_update_customer_not_found():
    sf = SalesforceConnector()

    customer = sf.update_customer(
        100,
        "unknown@gmail.com"
    )

    assert customer is None


def test_create_multiple_customers():
    sf = SalesforceConnector()

    sf.create_customer("A", "a@gmail.com", "Company A")
    customer = sf.create_customer(
        "B", "b@gmail.com", "Company B"
    )

    assert customer["id"] == 4
    assert len(sf.get_customers()) == 4


