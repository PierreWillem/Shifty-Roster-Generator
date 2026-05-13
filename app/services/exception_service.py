from typing import Dict, Any
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import ShiftException, RevisionEvent

async def create_exception(session: AsyncSession, payload: Dict[str, Any], created_by: str) -> Dict:
    ex = ShiftException(
        employee_id=payload["employee_id"],
        roster_date=payload["roster_date"],
        original_shift_code=payload.get("original_shift_code"),
        override_shift_code=payload["override_shift_code"],
        reason_code=payload["reason_code"],
        comments=payload.get("comments"),
        created_by=created_by,
    )
    session.add(ex)
    await session.flush()

    # append a revision event for audit/replay
    rev = RevisionEvent(
        entity_type="SHIFT_EXCEPTION",
        entity_id=str(ex.exception_id),
        payload={
            "employee_id": ex.employee_id,
            "roster_date": str(ex.roster_date),
            "override_shift_code": ex.override_shift_code,
            "reason_code": ex.reason_code,
        },
        created_by=created_by,
        revision_number=1,
    )
    session.add(rev)
    await session.commit()

    return {"exception_id": ex.exception_id, "status": "created"}

async def list_exceptions(session: AsyncSession, start_date=None, end_date=None):
    q = session.execute  # caller uses repository for real queries; placeholder
    return {"status": "not_implemented", "start_date": start_date, "end_date": end_date}
