
class SalesforceConnector:

    def __init__(self):
        self.customers = [
            {
                "id": 1,
                "name": "John",
                "email": "john@gmail.com",
                "company": "ABC Technologies"
            },
            {
                "id": 2,
                "name": "David",
                "email": "david@gmail.com",
                "company": "XYZ Solutions"
            }
        ]

    # Get all customers
    def get_customers(self):
        return self.customers

    # Get customer by ID
    def get_customer(self, customer_id):
        for customer in self.customers:
            if customer["id"] == customer_id:
                return customer

        return None

    # Create customer
    def create_customer(self, name, email, company):
        customer = {
            "id": len(self.customers) + 1,
            "name": name,
            "email": email,
            "company": company
        }

        self.customers.append(customer)

        return customer

    # Update customer
    def update_customer(self, customer_id, email):
        customer = self.get_customer(customer_id)

        if customer:
            customer["email"] = email
            return customer

        return None


if __name__ == "__main__":

    sf = SalesforceConnector()

    print("ALL CUSTOMERS")
    print(sf.get_customers())

    print("\nGET CUSTOMER")
    print(sf.get_customer(1))

    print("\nCREATE CUSTOMER")
    print(sf.create_customer(
        "Sudha",
        "sudha@gmail.com",
        "OpenAI Technologies"
    ))

    print("\nUPDATE CUSTOMER")
    print(sf.update_customer(1, "john_new@gmail.com"))