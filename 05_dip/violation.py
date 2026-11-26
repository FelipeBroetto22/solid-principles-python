class EmailChannel:
    def send(self, message):
        print(f"[EMAIL] {message}")


class NotificationService:
    def __init__(self):
        self.channel = EmailChannel()

    def notify(self, message):
        self.channel.send(message)


if __name__ == "__main__":
    service = NotificationService()
    service.notify("Your order has been shipped!")
