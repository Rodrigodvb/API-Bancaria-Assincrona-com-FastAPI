from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from . import models

async def create_user(db: AsyncSession, username: str, password: str):
    user = models.User(username=username, password=password)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


async def get_user(db: AsyncSession, username: str):
    result = await db.execute(select(models.User).where(models.User.username == username))
    return result.scalars().first()


async def create_account(db: AsyncSession, user_id: int):
    account = models.Account(user_id=user_id)
    db.add(account)
    await db.commit()
    await db.refresh(account)
    return account


async def create_transaction(db: AsyncSession, account_id: int, type: str, amount: float):
    account = await db.get(models.Account, account_id)

    if type == "withdraw" and account.balance < amount:
        raise Exception("Saldo insuficiente")

    if type == "deposit":
        account.balance += amount
    else:
        account.balance -= amount

    transaction = models.Transaction(
        type=type,
        amount=amount,
        account_id=account_id
    )

    db.add(transaction)
    await db.commit()
    await db.refresh(transaction)
    return transaction


async def get_transactions(db: AsyncSession, account_id: int):
    result = await db.execute(
        select(models.Transaction).where(models.Transaction.account_id == account_id)
    )
    return result.scalars().all()