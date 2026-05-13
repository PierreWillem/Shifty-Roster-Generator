from typing import Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import RevisionEvent

async def append_revision(session: AsyncSession, payload: Dict[str, Any], created_by: str, revision_number: int = 1):
    rev = RevisionEvent(
        entity_type=payload.get("entity_type", "UNKNOWN"),
        entity_id=payload.get("entity_id"),
        payload=payload.get("payload", payload),
        created_by=created_by,
        revision_number=revision_number,
    )
    session.add(rev)
    await session.commit()
    return {"revision_id": rev.id}
