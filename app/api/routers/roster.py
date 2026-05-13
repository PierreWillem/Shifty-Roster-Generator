from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List
from datetime import date
from app.services import baseline
from app.schemas import Rev0Request, Rev0Response
from app.services.solver_service import run_solver_demo
from app.services.simulation_service import run_simulation
from app.core.database import get_db
from app.services.solver_service import run_solver_db
from fastapi import Depends

router = APIRouter()


@router.get("/rev0", response_model=List[dict])
async def get_rev0(start_date: date = Query(...), end_date: date = Query(...), crew_offset: int = 0):
    if end_date < start_date:
        raise HTTPException(status_code=400, detail="end_date must be >= start_date")
    days = baseline.rev0_for_period(start_date, end_date, crew_offset)
    return days


@router.post("/recalculate")
async def recalculate_demo(start_date: date = Query(...), days: int = Query(14)):
    # Demo runner: build a small personnel pool and run solver. In production,
    # this would pull from DB, apply Rev0 + event overlays and run incremental solve.
    sample_personnel = [
        {"employee_id": 1, "role_classification": "FOREMAN", "overtime_hours_30d": 0, "shutdown_certified": True},
        {"employee_id": 2, "role_classification": "PA_PANEL", "overtime_hours_30d": 5},
        {"employee_id": 3, "role_classification": "PA_PANEL", "overtime_hours_30d": 2},
        {"employee_id": 4, "role_classification": "PA_OUTSIDE", "overtime_hours_30d": 1},
        {"employee_id": 5, "role_classification": "PC", "overtime_hours_30d": 0},
        {"employee_id": 6, "role_classification": "PC", "overtime_hours_30d": 0},
        {"employee_id": 7, "role_classification": "PC", "overtime_hours_30d": 0},
        {"employee_id": 8, "role_classification": "PC", "overtime_hours_30d": 0},
    ]
    result = run_solver_demo(sample_personnel, start_date, days=days)
    return result


@router.post("/simulation/run")
async def simulation_run(start_date: date = Query(...), days: int = Query(14), payload: dict = {}):
    """Run a sandboxed simulation that does not modify production state.

    Saves results to configured `SIMULATION_PATH` (default O:/RosterSystem/simulations).
    """
    sim = run_simulation(payload, start_date, days=days)
    return sim


@router.post("/recalculate_db")
async def recalculate_db(start_date: date = Query(...), days: int = Query(14), db=Depends(get_db)):
    """Run solver using DB-backed inputs (personnel + overlays)."""
    result = await run_solver_db(db, start_date, days=days)
    return result
