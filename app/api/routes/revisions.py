from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Any, Dict
from app.core.database import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.revision_service import append_revision

router = APIRouter()

class RevisionCreate(BaseModel):
    entity_type: str
    entity_id: str
    payload: Dict[str, Any]

@router.post("/")
async def post_revision(payload: RevisionCreate, db: AsyncSession = Depends(get_db)):
    res = await append_revision(db, payload.dict(), created_by="system", revision_number=1)
    return res

@router.get("/")
async def list_revisions():
    return {"status": "not implemented"}
