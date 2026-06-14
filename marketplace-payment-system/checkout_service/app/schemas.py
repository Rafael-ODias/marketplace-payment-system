from pydantic import BaseModel

class CheckoutRequest(BaseModel):
    customer: str
    amount: float
    payment_method: str

class CheckoutResponse(BaseModel):
    success: bool
    message: str
    payment_method: str
    amount: float
    customer: str
    notification: str
