from fastapi import FastAPI
from app.db.models import Base
from app.db.session import engine
from app.routes import auth, bank

app = FastAPI(
    title="API Bancária",
    description="API para depósitos, saques e extrato bancário",
    version="1.0.0"
)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# app = FastAPI(title="API Bancária")

app.include_router(auth.router)
app.include_router(bank.router)
