from pydantic import BaseModel

class AccountResponse(BaseModel):
    id: int
    balance: float

    class Config:
        from_attributes = True
