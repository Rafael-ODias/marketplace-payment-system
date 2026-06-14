from abc import ABC, abstractmethod
from app.domain.entities import PaymentResult

class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, customer: str, amount: float) -> PaymentResult:
        pass

class PixPayment(PaymentMethod):
    def pay(self, customer: str, amount: float) -> PaymentResult:
        return PaymentResult(
            success=True,
            message=f"Pagamento de R$ {amount:.2f} via Pix realizado para {customer}.",
            method="PIX",
            amount=amount,
            customer=customer,
        )

class CreditCardPayment(PaymentMethod):
    def pay(self, customer: str, amount: float) -> PaymentResult:
        return PaymentResult(
            success=True,
            message=f"Pagamento de R$ {amount:.2f} via Cartão de Crédito realizado para {customer}.",
            method="CREDIT_CARD",
            amount=amount,
            customer=customer,
        )

class BoletoPayment(PaymentMethod):
    def pay(self, customer: str, amount: float) -> PaymentResult:
        return PaymentResult(
            success=True,
            message=f"Pagamento de R$ {amount:.2f} via Boleto gerado para {customer}.",
            method="BOLETO",
            amount=amount,
            customer=customer,
        )


def payment_strategy_factory(method: str) -> PaymentMethod | None:
    match method.upper():
        case "PIX":
            return PixPayment()
        case "CREDIT_CARD":
            return CreditCardPayment()
        case "BOLETO":
            return BoletoPayment()
        case _:
            return None
