from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from decimal import Decimal
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Account, Transaction
from app.schemas import (
    AccountResponse,
    BalanceResponse,
    TransferRequest,
    TransactionResponse
)

app = FastAPI(
    title="Banking Payment API",
    description="Banking system for QA testing",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/accounts", response_model=list[AccountResponse])
def get_accounts(db: Session = Depends(get_db)):
    return db.query(Account).order_by(Account.account_id).all()


@app.get("/accounts/{account_id}", response_model=AccountResponse)
def get_account(account_id: int, db: Session = Depends(get_db)):
    account = db.get(Account, account_id)

    if account is None:
        raise HTTPException(404, "Account not found")

    return account


@app.get("/accounts/{account_id}/balance",
         response_model=BalanceResponse)
def get_balance(account_id: int, db: Session = Depends(get_db)):
    account = db.get(Account, account_id)

    if account is None:
        raise HTTPException(404, "Account not found")

    return account


@app.post("/transfers",
          response_model=TransactionResponse,
          status_code=201)
def create_transfer(
    request: TransferRequest,
    db: Session = Depends(get_db)
):
    if request.sender_id == request.receiver_id:
        raise HTTPException(400, "Cannot transfer to same account")

    accounts = db.execute(
        select(Account)
        .where(Account.account_id.in_([
            request.sender_id,
            request.receiver_id
        ]))
        .order_by(Account.account_id)
        .with_for_update()
    ).scalars().all()

    account_map = {
        account.account_id: account
        for account in accounts
    }

    sender = account_map.get(request.sender_id)
    receiver = account_map.get(request.receiver_id)

    if sender is None or receiver is None:
        raise HTTPException(404, "Account not found")

    if sender.status != "ACTIVE":
        raise HTTPException(400, "Sender account is not active")

    if receiver.status != "ACTIVE":
        raise HTTPException(400, "Receiver account is not active")

    if sender.currency != receiver.currency:
        raise HTTPException(400, "Currency mismatch")

    if sender.balance < request.amount:
        raise HTTPException(400, "Insufficient funds")

    max_balance = Decimal("9999999999999999.99")

    if receiver.balance + request.amount > max_balance:
        raise HTTPException(400, "Receiver balance limit exceeded")

    sender.balance -= request.amount
    receiver.balance += request.amount

    transaction = Transaction(
        sender_id=request.sender_id,
        receiver_id=request.receiver_id,
        amount=request.amount,
        status="COMPLETED"
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    return transaction


@app.get("/transactions",
         response_model=list[TransactionResponse])
def get_transactions(db: Session = Depends(get_db)):
    return db.query(Transaction).order_by(
        Transaction.transaction_id
    ).all()


@app.get("/transactions/{transaction_id}",
         response_model=TransactionResponse)
def get_transaction(
    transaction_id: int,
    db: Session = Depends(get_db)
):
    transaction = db.get(Transaction, transaction_id)

    if transaction is None:
        raise HTTPException(404, "Transaction not found")

    return transaction

STATIC_DIR = Path(__file__).resolve().parent / "static"

app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(STATIC_DIR / "index.html")