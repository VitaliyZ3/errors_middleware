import logging
from fastapi import FastAPI, Request
from src.exception import InsufficientFundsError, AmountCantBeZeroError
from src.middleware import ErrorHandlingMiddleware
from src.posts.routes import posts_router

logger = logging.getLogger(__name__)

app = FastAPI()
app.add_middleware(ErrorHandlingMiddleware)
app.include_router(posts_router)


@app.post("/withdraw")
async def withdraw(amount: float):
    current_balance = 50.0
    if amount > current_balance:
        raise InsufficientFundsError(balance=current_balance, amount=amount)
    if amount == 0:
        raise AmountCantBeZeroError()
    return {"message": "Кошти успішно знято"}