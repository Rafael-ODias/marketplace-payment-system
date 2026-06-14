from app.adapters.logger import Logger
from app.domain.entities import PaymentResult
from app.domain.payment import PaymentMethod

class ProcessPaymentUseCase:
    def __init__(self, payment_method: PaymentMethod, logger: Logger):
        self.payment_method = payment_method
        self.logger = logger

    def execute(self, customer: str, amount: float) -> PaymentResult:
        self.logger.registrar(f"Processando pagamento para {customer}: R$ {amount:.2f}")
        result = self.payment_method.pay(customer, amount)
        self.logger.registrar(f"Resultado do pagamento: {result.message}")
        return result
