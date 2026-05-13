from typing import List, Dict, Optional
from app.solver.engine import IndustrialRosterEngine
from datetime import date
from app.core.database import AsyncSession
from app.services.inputs import build_solver_inputs
from fastapi.concurrency import run_in_threadpool


def run_solver_demo(personnel: List[Dict], start_date: date, days: int = 14, previous: Optional[Dict[int, Dict[int, str]]] = None) -> Dict:
    weights = {
        "coverage_stability": 100,
        "fatigue_penalty": -95,
        "overtime_penalty": -50,
        "weekend_balance": 40,
        "sc_activation_penalty": -25,
        "crew_consistency": 30,
        "override_penalty": -15,
        "stability_penalty": -80,
    }

    engine = IndustrialRosterEngine(
        personnel=personnel,
        days=days,
        weights=weights,
        previous_assignments=previous,
    )
    engine.add_single_shift_per_day_constraint()
    engine.add_coverage_constraints({"FOREMAN": 1, "PA_PANEL": 2, "PA_OUTSIDE": 1, "PC": 4})
    engine.add_fatigue_constraints()
    engine.build_objective()
    result = engine.solve(time_limit_seconds=20)
    return result


async def run_solver_db(session: AsyncSession, start_date: date, days: int = 14) -> Dict:
    personnel, previous = await build_solver_inputs(session, start_date, days)

    # run the CPU-bound solver in a threadpool to avoid blocking the event loop
    def _run():
        return run_solver_demo(personnel, start_date, days=days, previous=previous)

    result = await run_in_threadpool(_run)
    return result
