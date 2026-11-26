class Order:
    def __init__(self, customer, email, items):
        self.customer = customer
        self.email = email
        self.items = items

    def calculate_total(self):
        return sum(self.items)


class OrderRepository:
    def save(self, order):
        print(f"Order for {order.customer} saved to the database. Total: $ {order.calculate_total():.2f}")


class EmailNotifier:
    def send_confirmation(self, order):
        print(f"Sending confirmation email to {order.email}")


if __name__ == "__main__":
    order = Order("Maria", "maria@email.com", [50.0, 30.0, 20.0])

    repository = OrderRepository()
    repository.save(order)

    notifier = EmailNotifier()
    notifier.send_confirmation(order)
