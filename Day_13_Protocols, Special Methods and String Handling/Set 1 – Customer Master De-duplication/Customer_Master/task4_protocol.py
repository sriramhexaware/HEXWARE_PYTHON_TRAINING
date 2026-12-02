
from typing import Protocol


# Protocol
class Notifier(Protocol):

    def send(self, message: str) -> None:
        ...


# Email Notifier
class EmailNotifier:

    def send(self, message: str) -> None:
        print("Email Notification:", message)


# SMS Notifier
class SmsNotifier:

    def send(self, message: str) -> None:
        print("SMS Notification:", message)


# Common function
def notify(obj: Notifier) -> None:
    obj.send("Your account has been created!")


email = EmailNotifier()
sms = SmsNotifier()

notify(email)
notify(sms)
