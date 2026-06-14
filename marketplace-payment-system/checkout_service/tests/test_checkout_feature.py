import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from app.usecases.checkout import CheckoutUseCase
from app.adapters.notification_factory import NotificationFactory
from app.adapters.logger import Logger

scenarios("features/checkout.feature")

class FakePaymentClient:
    def __init__(self, response):
        self.response = response

    def send(self, payload):
        return self.response

@given(parsers.parse('que o cliente "{customer}" quer pagar R$ {amount} usando {method}'), target_fixture='checkout_context')
def checkout_context(customer, amount, method):
    response = {
        "success": True,
        "message": f"Pagamento via {method} aprovado.",
        "method": method,
        "amount": float(amount),
        "customer": customer,
    }
    return {
        "payment_client": FakePaymentClient(response),
        "customer": customer,
        "amount": float(amount),
        "payment_method": method,
        "result": None,
    }

@when('o checkout for processado')
def process_checkout(checkout_context):
    usecase = CheckoutUseCase(
        checkout_context["payment_client"],
        NotificationFactory(),
        Logger(),
    )
    checkout_context["result"] = usecase.execute(
        checkout_context["customer"],
        checkout_context["amount"],
        checkout_context["payment_method"],
    )

@then('o pagamento deve ser aprovado')
def payment_approved(checkout_context):
    assert checkout_context["result"].success is True

@then('uma notificação por email deve ser enviada')
def email_notification_sent(checkout_context):
    assert checkout_context["result"].notification == "Email enviada"
