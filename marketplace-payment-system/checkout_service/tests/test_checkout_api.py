from fastapi.testclient import TestClient
from app.main import app


def test_checkout_endpoint_returns_success(monkeypatch):
    class FakePaymentClient:
        def send(self, payload):
            return {
                "success": True,
                "message": "Pagamento via PIX aprovado.",
                "method": payload["method"],
                "amount": payload["amount"],
                "customer": payload["customer"],
            }

    monkeypatch.setattr("app.main.payment_client", FakePaymentClient())
    client = TestClient(app)

    payload = {
        "customer": "Teste API",
        "amount": 99.90,
        "payment_method": "PIX",
    }

    response = client.post("/checkout", json=payload)

    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["payment_method"] == "PIX"
    assert data["notification"] == "Email enviada"
