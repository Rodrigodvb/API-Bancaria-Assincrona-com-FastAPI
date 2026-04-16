from pydantic import BaseModel, ConfigDict

class UserCreate(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TransactionCreate(BaseModel):
    type: str
    amount: float


class TransactionOut(BaseModel):
    id: int
    type: str
    amount: float

    model_config = ConfigDict(from_attributes=True)