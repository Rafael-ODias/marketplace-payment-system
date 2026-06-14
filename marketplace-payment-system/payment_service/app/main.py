from fastapi import FastAPI, HTTPException
from app.schemas import PaymentRequest, PaymentResponse
from app.usecases.process_payment import ProcessPaymentUseCase
from app.adapters.logger import Logger
from app.domain.payment import payment_strategy_factory

app = FastAPI(title="Payment Service")
logger = Logger()

@app.post("/pay", response_model=PaymentResponse)
async def pay(request: PaymentRequest):
    logger.registrar(f"Recebido pagamento: {request.method} R$ {request.amount:.2f} para {request.customer}")
    strategy = payment_strategy_factory(request.method)
    if strategy is None:
        raise HTTPException(status_code=400, detail="Método de pagamento inválido")

    usecase = ProcessPaymentUseCase(strategy, logger)
    result = usecase.execute(request.customer, request.amount)
    return result
