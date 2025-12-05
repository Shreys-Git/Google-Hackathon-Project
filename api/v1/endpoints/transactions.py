from fastapi import APIRouter

router = APIRouter(
    prefix="/transactions",
    tags=["transactions"]
)

@router.get("/")
async def email_transactions():
    return "Found the API"