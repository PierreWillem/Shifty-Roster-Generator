from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import ShiftException
from typing import List
from datetime import date

async def get_exceptions_between(session: AsyncSession, start_date: date, end_date: date) -> List[ShiftException]:
    q = select(ShiftException).where(ShiftException.roster_date >= start_date).where(ShiftException.roster_date <= end_date)
    res = await session.execute(q)
    return res.scalars().all()
