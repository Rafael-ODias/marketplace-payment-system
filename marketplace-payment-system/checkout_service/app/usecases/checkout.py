from app.adapters.logger import Logger
from app.adapters.payment_client import PaymentClient
from app.adapters.notification_factory import NotificationFactory
from app.domain.order import OrderResult

class CheckoutUseCase:
    def __init__(self, payment_client: PaymentClient, notification_factory: NotificationFactory, logger: Logger):
        self.payment_client = payment_client
        self.notification_factory = notification_factory
        self.logger = logger

    def execute(self, customer: str, amount: float, payment_method: str) -> OrderResult:
        self.logger.registrar("Iniciando caso de uso de checkout")
        payment_payload = {
            "customer": customer,
            "amount": amount,
            "method": payment_method,
        }

        payment_response = self.payment_client.send(payment_payload)
        notification = self.notification_factory.create("EMAIL")
        notification.send(customer, payment_response["message"])

        message = f"Checkout concluído para {customer} com {payment_method}."
        self.logger.registrar(message)

        return OrderResult(
            success=payment_response["success"],
            message=message,
            payment_method=payment_method,
            amount=amount,
            customer=customer,
            notification=f"{notification.name} enviada",
        )
