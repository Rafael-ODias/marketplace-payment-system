import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import CheckoutRequest, CheckoutResponse
from app.usecases.checkout import CheckoutUseCase
from app.adapters.payment_client import PaymentClient
from app.adapters.notification_factory import NotificationFactory
from app.adapters.logger import Logger

app = FastAPI(title="Checkout Service")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

PAYMENT_URL = os.getenv("PAYMENT_URL", "http://localhost:8000/pay")
logger = Logger()
payment_client = PaymentClient(PAYMENT_URL)
notification_factory = NotificationFactory()

@app.post("/checkout", response_model=CheckoutResponse)
async def checkout(request: CheckoutRequest):
    logger.registrar(f"Recebido checkout para {request.customer} com R$ {request.amount:.2f}")
    payment_method = request.payment_method

    usecase = CheckoutUseCase(payment_client, notification_factory, logger)
    try:
        response = usecase.execute(request.customer, request.amount, payment_method)
        return response
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
