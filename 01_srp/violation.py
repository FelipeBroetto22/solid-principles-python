class Order:
    def __init__(self, customer, email, items):
        self.customer = customer
        self.email = email
        self.items = items

    def calculate_total(self):
        return sum(self.items)

    def save_to_database(self):
        print(f"Order for {self.customer} saved to the database. Total: $ {self.calculate_total():.2f}")

    def send_email(self):
        print(f"Sending confirmation email to {self.email}")


if __name__ == "__main__":
    order = Order("Maria", "maria@email.com", [50.0, 30.0, 20.0])
    order.save_to_database()
    order.send_email()
