from fastapi import APIRouter, Depends, HTTPException
from app.core.database import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from typing import Optional
from app.services.exception_service import create_exception

router = APIRouter()

class ExceptionCreate(BaseModel):
    employee_id: int
    roster_date: str
    original_shift_code: Optional[str]
    override_shift_code: str
    reason_code: str
    comments: Optional[str]

@router.post("/")
async def post_exception(payload: ExceptionCreate, db: AsyncSession = Depends(get_db)):
    result = await create_exception(db, payload.dict(), created_by="system")
    return result

@router.get("/")
async def get_exceptions():
    return {"status": "not implemented"}
