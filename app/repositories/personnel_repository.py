from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import Personnel
from typing import List, Dict

async def get_active_personnel(session: AsyncSession) -> List[Dict]:
    q = select(Personnel).where(Personnel.active_status == True)
    res = await session.execute(q)
    rows = res.scalars().all()
    out = []
    for p in rows:
        out.append({
            "employee_id": p.employee_id,
            "employee_number": p.employee_number,
            "full_name": p.full_name,
            "role_classification": p.role_classification.value if p.role_classification else None,
            "crew_assignment": p.crew_assignment.value if p.crew_assignment else None,
            "overtime_hours_30d": p.overtime_hours_30d,
            "shutdown_certified": p.shutdown_certified,
        })
    return out
