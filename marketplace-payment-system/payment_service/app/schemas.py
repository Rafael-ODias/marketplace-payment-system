from pydantic import BaseModel

class PaymentRequest(BaseModel):
    customer: str
    amount: float
    method: str

class PaymentResponse(BaseModel):
    success: bool
    message: str
    method: str
    amount: float
    customer: str
