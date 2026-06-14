import httpx
from typing import Any

class PaymentClient:
    def __init__(self, payment_url: str):
        self.payment_url = payment_url

    def send(self, payload: dict[str, Any]) -> dict[str, Any]:
        with httpx.Client(timeout=10.0) as client:
            response = client.post(self.payment_url, json=payload)
            response.raise_for_status()
            return response.json()
