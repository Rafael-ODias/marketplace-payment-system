from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, customer: str, message: str) -> None:
        pass

    @property
    @abstractmethod
    def name(self) -> str:
        pass

class EmailNotification(Notification):
    @property
    def name(self) -> str:
        return "Email"

    def send(self, customer: str, message: str) -> None:
        print(f"[NOTIFICATION] Enviando e-mail para {customer}: {message}")

class NotificationFactory:
    def create(self, notification_type: str) -> Notification:
        if notification_type.upper() == "EMAIL":
            return EmailNotification()
        raise ValueError(f"Tipo de notificação desconhecido: {notification_type}")
