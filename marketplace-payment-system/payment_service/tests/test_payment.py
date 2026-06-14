import pytest
from app.domain.payment import PixPayment, CreditCardPayment, BoletoPayment, payment_strategy_factory
from app.adapters.logger import Logger
from app.usecases.process_payment import ProcessPaymentUseCase

@pytest.fixture(autouse=True)
def logger():
    return Logger()

@pytest.mark.parametrize(
    "payment_class, method_name",
    [
        (PixPayment, "PIX"),
        (CreditCardPayment, "CREDIT_CARD"),
        (BoletoPayment, "BOLETO"),
    ],
)
def test_payment_strategy_factory_returns_payment_method(payment_class, method_name):
    strategy = payment_strategy_factory(method_name)
    assert isinstance(strategy, payment_class)

@pytest.mark.parametrize(
    "method_name, amount, expected_message",
    [
        ("PIX", 100.0, "via Pix realizado"),
        ("CREDIT_CARD", 200.5, "via Cartão de Crédito realizado"),
        ("BOLETO", 300.0, "via Boleto gerado"),
    ],
)
def test_process_payment_usecase_executes_registered_method(method_name, amount, expected_message, logger):
    strategy = payment_strategy_factory(method_name)
    usecase = ProcessPaymentUseCase(strategy, logger)
    result = usecase.execute("Cliente Teste", amount)

    assert result.success is True
    assert expected_message in result.message
    assert result.amount == amount
