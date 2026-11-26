from abc import ABC, abstractmethod


class NotificationChannel(ABC):
    @abstractmethod
    def send(self, message):
        pass


class EmailChannel(NotificationChannel):
    def send(self, message):
        print(f"[EMAIL] {message}")


class SmsChannel(NotificationChannel):
    def send(self, message):
        print(f"[SMS] {message}")


class NotificationService:
    def __init__(self, channel: NotificationChannel):
        self.channel = channel

    def notify(self, message):
        self.channel.send(message)


if __name__ == "__main__":
    by_email = NotificationService(EmailChannel())
    by_sms = NotificationService(SmsChannel())

    by_email.notify("Your order has been shipped!")
    by_sms.notify("Your order has been shipped!")
