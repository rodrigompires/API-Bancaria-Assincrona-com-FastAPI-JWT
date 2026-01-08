from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models import Account, Transaction

async def create_transaction(
    db: AsyncSession,
    account: Account,
    amount: float,
    type_: str
):
    if amount <= 0:
        raise ValueError("Valor deve ser positivo")

    if type_ == "withdraw" and account.balance < amount:
        raise ValueError("Saldo insuficiente")

    if type_ == "withdraw":
        account.balance -= amount
    else:
        account.balance += amount

    transaction = Transaction(
        type=type_,
        amount=amount,
        account=account
    )

    db.add(transaction)
    await db.commit()
    await db.refresh(account)

    return transaction
