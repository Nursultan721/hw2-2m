class Notification:
    def __init__(self, user, message):
        self.user = user
        self.message = message

    def send(self):
        pass


class EmailNotification(Notification):
    def send(self):
        print(f"Email -> {self.user}: {self.message}")


class SMSNotification(Notification):
    def send(self):
        print(f"SMS -> {self.user}: {self.message}")


class TelegramNotification(Notification):
    def send(self):
        print(f"Telegram -> {self.user}: {self.message}")


def notify_all(notifications):
    for notification in notifications:
        notification.send()


notifications = [
    EmailNotification("Ali", "Hello Email"),
    SMSNotification("Ali", "Hello SMS"),
    TelegramNotification("Ali", "Hello Telegram")
]

notify_all(notifications)






class Transport:
    def __init__(self, name, speed):
        self.name = name
        self.speed = speed

    def move(self):
        pass


class Car(Transport):
    def move(self):
        print(f"Автомобиль {self.name} едет со скоростью {self.speed} км/ч.")


class Plane(Transport):
    def move(self):
        print(f"Самолёт {self.name} летит со скоростью {self.speed} км/ч.")


class Boat(Transport):
    def move(self):
        print(f"Лодка {self.name} плывёт со скоростью {self.speed} км/ч.")


def start_trip(transports):
    for transport in transports:
        transport.move()


transports = [
    Car("BMW", 120),
    Plane("Boeing", 900),
    Boat("Yacht", 60)
]

start_trip(transports)