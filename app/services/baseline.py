from datetime import datetime, date, timedelta
from typing import List
from app.core.config import get_settings

settings = get_settings()

BASELINE_CYCLE = [
    "M","M","N","N","DO","SC","NDO",
    "SC","DO","M","M","N","N","N",
    "NDO","SC","SC","DO","M","M","M",
    "N","N","NDO","SC","SC","DO","NDO"
]
CYCLE_LENGTH = 28
ANCHOR_DATE = datetime.fromisoformat(settings.ANCHOR_DATE).date()
BASE_INDEXS = {1:0, 4:7, 2:14, 3:21}


def validate_baseline():
    if len(BASELINE_CYCLE) != CYCLE_LENGTH:
        raise ValueError("Baseline cycle length mismatch")


def calculated_index_for_date(requested_date: date, base_index: int, crew_offset: int = 0) -> int:
    delta_days = (requested_date - ANCHOR_DATE).days
    calculated_index = (base_index + delta_days + crew_offset) % CYCLE_LENGTH
    return calculated_index


def rev0_for_period(start_date: date, end_date: date, crew_offset: int = 0) -> List[dict]:
    validate_baseline()
    days = []
    current = start_date
    while current <= end_date:
        # determine crew phase index using base index for shift 1
        idx = calculated_index_for_date(current, BASE_INDEXS[1], crew_offset)
        code = BASELINE_CYCLE[idx]
        days.append({"date": current.isoformat(), "index": idx, "code": code})
        current += timedelta(days=1)
    return days

if __name__ == "__main__":
    # quick local demo
    from datetime import date
    print(rev0_for_period(date(2026,1,12), date(2026,2,10)))
