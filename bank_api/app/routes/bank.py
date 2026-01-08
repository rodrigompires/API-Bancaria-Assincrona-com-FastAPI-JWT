from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import get_db
from app.models.account import Account
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate
from datetime import datetime

router = APIRouter(prefix="/bank", tags=["Bank"])

@router.post("/deposit")
async def deposit(data: TransactionCreate, db: AsyncSession = Depends(get_db)):
    if data.amount <= 0:
        raise HTTPException(400, "Valor inválido")

    account = await db.get(Account, data.account_id)
    account.balance += data.amount

    db.add(Transaction(
        type="DEPOSIT",
        amount=data.amount,
        account_id=account.id,
        created_at=datetime.utcnow()
    ))
    await db.commit()
    return {"msg": "Depósito realizado"}

@router.post("/withdraw")
async def withdraw(data: TransactionCreate, db: AsyncSession = Depends(get_db)):
    account = await db.get(Account, data.account_id)

    if data.amount <= 0:
        raise HTTPException(400, "Valor inválido")

    if account.balance < data.amount:
        raise HTTPException(400, "Saldo insuficiente")

    account.balance -= data.amount

    db.add(Transaction(
        type="WITHDRAW",
        amount=data.amount,
        account_id=account.id,
        created_at=datetime.utcnow()
    ))
    await db.commit()
    return {"msg": "Saque realizado"}

@router.get("/statement/{account_id}")
async def statement(account_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Transaction).where(Transaction.account_id == account_id)
    )
    return result.scalars().all()
