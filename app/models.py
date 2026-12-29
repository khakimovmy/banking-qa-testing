from sqlalchemy import (
    Column, Integer, String, Numeric,
    ForeignKey, DateTime, CheckConstraint, func
)

from app.database import Base


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(Integer, primary_key=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)


class Account(Base):
    __tablename__ = "accounts"

    account_id = Column(Integer, primary_key=True)
    customer_id = Column(
        Integer, ForeignKey("customers.customer_id"),
        nullable=False
    )
    balance = Column(Numeric(18, 2), nullable=False, default=0)
    currency = Column(String(3), nullable=False, default="UZS")
    status = Column(String(20), nullable=False, default="ACTIVE")

    __table_args__ = (
        CheckConstraint("balance >= 0", name="check_balance"),
        CheckConstraint(
            "status IN ('ACTIVE', 'BLOCKED', 'CLOSED')",
            name="check_account_status"
        ),
    )


class Transaction(Base):
    __tablename__ = "transactions"

    transaction_id = Column(Integer, primary_key=True)
    sender_id = Column(
        Integer, ForeignKey("accounts.account_id"),
        nullable=False
    )
    receiver_id = Column(
        Integer, ForeignKey("accounts.account_id"),
        nullable=False
    )
    amount = Column(Numeric(18, 2), nullable=False)
    status = Column(String(20), nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    __table_args__ = (
        CheckConstraint("amount > 0", name="check_amount"),
        CheckConstraint(
            "sender_id != receiver_id",
            name="check_different_accounts"
        ),
        CheckConstraint(
            "status IN ('PENDING', 'COMPLETED', 'FAILED')",
            name="check_transaction_status"
        ),
    )