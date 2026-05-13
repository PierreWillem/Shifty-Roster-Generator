from typing import List, Dict, Tuple
from datetime import date, timedelta
from app.repositories.personnel_repository import get_active_personnel
from app.repositories.exception_repository import get_exceptions_between
from app.repositories.revision_repository import get_revisions_between
from app.services import baseline
from app.core.database import AsyncSession

CREW_OFFSETS = {"SHIFT_1": 0, "SHIFT_2": 7, "SHIFT_3": 14, "SHIFT_4": 21}

async def build_solver_inputs(session: AsyncSession, start_date: date, days: int) -> Tuple[List[Dict], Dict[int, Dict[int,str]]]:
    end_date = start_date + timedelta(days=days-1)
    personnel = await get_active_personnel(session)

    # prepare previous_assignments mapping employee_id -> {day_index: shift_code}
    previous_assignments = {}

    # prepare baseline codes for date range once
    baseline_days = baseline.rev0_for_period(start_date, end_date, crew_offset=0)
    # baseline_days is list of dicts with date/index,code corresponding to crew_offset 0

    # load exceptions and revision events
    exceptions = await get_exceptions_between(session, start_date, end_date)
    revisions = await get_revisions_between(session, start_date, end_date)

    # map exceptions by (employee_id, date)
    exc_map = {}
    for ex in exceptions:
        key = (ex.employee_id, ex.roster_date.isoformat())
        exc_map[key] = ex

    # map revision events that look like shift overrides (best-effort)
    rev_map = {}
    for ev in revisions:
        payload = getattr(ev, "payload", None)
        if payload and isinstance(payload, dict):
            # expect keys 'employee_id', 'roster_date', 'shift_code'
            eid = payload.get('employee_id')
            rd = payload.get('roster_date')
            sc = payload.get('shift_code')
            if eid and rd and sc:
                rev_map[(eid, rd)] = sc

    # build previous_assignments
    for p in personnel:
        e = p['employee_id']
        crew = p.get('crew_assignment') or 'SHIFT_1'
        offset = CREW_OFFSETS.get(crew, 0)
        previous_assignments[e] = {}
        for idx, day in enumerate(baseline_days):
            # compute index with crew offset
            # original baseline.rev0_for_period used crew_offset param but we precomputed with 0; recompute index
            # get date
            dstr = day['date']
            d = date.fromisoformat(dstr)
            # get shift for crew offset
            code = baseline.BASELINE_CYCLE[(day['index'] + offset) % baseline.CYCLE_LENGTH]
            # check for exception override
            ex = exc_map.get((e, dstr))
            if ex and ex.override_shift_code:
                code = ex.override_shift_code
            # check revision override
            if (e, dstr) in rev_map:
                code = rev_map[(e, dstr)]
            previous_assignments[e][idx] = code

    return personnel, previous_assignments
