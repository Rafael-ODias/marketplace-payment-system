from pydantic import BaseModel

class OrderResult(BaseModel):
    success: bool
    message: str
    payment_method: str
    amount: float
    customer: str
    notification: str
