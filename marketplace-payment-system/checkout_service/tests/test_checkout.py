from unittest.mock import Mock

import pytest
from app.usecases.checkout import CheckoutUseCase
from app.adapters.notification_factory import NotificationFactory
from app.adapters.logger import Logger

class FakePaymentClient:
    def __init__(self, response):
        self.response = response

    def send(self, payload):
        return self.response

@pytest.fixture
def logger():
    return Logger()

@pytest.fixture
def notification_factory():
    return NotificationFactory()

def test_checkout_usecase_calls_payment_service(logger, notification_factory):
    fake_response = {
        "success": True,
        "message": "Pagamento aprovado.",
        "method": "PIX",
        "amount": 120.0,
        "customer": "Cliente Unit",
    }
    payment_client = FakePaymentClient(fake_response)
    usecase = CheckoutUseCase(payment_client, notification_factory, logger)

    result = usecase.execute("Cliente Unit", 120.0, "PIX")

    assert result.success is True
    assert "Checkout concluído" in result.message
    assert result.notification == "Email enviada"
    assert result.amount == 120.0

def test_checkout_usecase_rejects_invalid_notification_type(logger):
    fake_response = {
        "success": True,
        "message": "Pagamento aprovado.",
        "method": "PIX",
        "amount": 90.0,
        "customer": "Cliente Unit",
    }
    payment_client = FakePaymentClient(fake_response)
    class BadNotificationFactory:
        def create(self, notification_type):
            raise ValueError("Não há notificador")

    usecase = CheckoutUseCase(payment_client, BadNotificationFactory(), logger)

    with pytest.raises(ValueError):
        usecase.execute("Cliente Unit", 90.0, "PIX")
