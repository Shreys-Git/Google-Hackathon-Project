from fastapi import APIRouter

router = APIRouter(
    prefix="/transactions"
)

@router.get("/")
async def initiate_transactions():
    return "Transactions Initiated"