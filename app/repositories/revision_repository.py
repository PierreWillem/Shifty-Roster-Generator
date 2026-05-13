from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import RevisionEvent
from typing import List
from datetime import date

async def get_revisions_between(session: AsyncSession, start_date: date, end_date: date) -> List[RevisionEvent]:
    q = select(RevisionEvent).where(RevisionEvent.created_at >= start_date).where(RevisionEvent.created_at <= end_date)
    res = await session.execute(q)
    return res.scalars().all()
