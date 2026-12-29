from decimal import Decimal
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class AccountResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    account_id: int
    customer_id: int
    balance: Decimal
    currency: str
    status: str


class BalanceResponse(BaseModel):
    account_id: int
    balance: Decimal
    currency: str


class TransferRequest(BaseModel):
    sender_id: int = Field(gt=0)
    receiver_id: int = Field(gt=0)
    amount: Decimal = Field(
        gt=0,
        max_digits=18,
        decimal_places=2
    )


class TransactionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    transaction_id: int
    sender_id: int
    receiver_id: int
    amount: Decimal
    status: str
    created_at: datetime