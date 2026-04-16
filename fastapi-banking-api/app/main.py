from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from .database import engine, Base, get_db
from . import crud, schemas, auth
from contextlib import asynccontextmanager

app = FastAPI()

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
app = FastAPI(lifespan=lifespan)

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)


@app.post("/register")
async def register(user: schemas.UserCreate, db: AsyncSession = Depends(get_db)):
    hashed = auth.hash_password(user.password)
    return await crud.create_user(db, user.username, hashed)


@app.post("/login")
async def login(user: schemas.UserCreate, db: AsyncSession = Depends(get_db)):
    db_user = await crud.get_user(db, user.username)

    if not db_user or not auth.verify_password(user.password, db_user.password):
        raise HTTPException(status_code=400, detail="Credenciais inválidas")

    token = auth.create_access_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}


@app.post("/accounts/{account_id}/transactions")
async def create_transaction(
    account_id: int,
    transaction: schemas.TransactionCreate,
    db: AsyncSession = Depends(get_db)
):
    return await crud.create_transaction(
        db,
        account_id,
        transaction.type,
        transaction.amount
    )


@app.get("/accounts/{account_id}/transactions")
async def get_transactions(account_id: int, db: AsyncSession = Depends(get_db)):
    return await crud.get_transactions(db, account_id)