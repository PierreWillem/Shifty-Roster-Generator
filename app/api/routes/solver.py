from fastapi import APIRouter
from datetime import date
from typing import List
from app.services.solver_service import run_solver_demo

router = APIRouter()

@router.post('/run')
async def run_solver(start_date: date, days: int = 14):
    # In production, load personnel from DB and apply overlays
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
    return run_solver_demo(sample_personnel, start_date, days)
