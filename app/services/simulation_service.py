import json
from datetime import datetime, date
from pathlib import Path
from typing import Dict, Any
from app.core.config import get_settings
from app.services.solver_service import run_solver_demo

settings = get_settings()


def ensure_simulation_path():
    p = Path(settings.SIMULATION_PATH)
    p.mkdir(parents=True, exist_ok=True)
    return p


def run_simulation(scenario: Dict[str, Any], start_date: date, days: int = 14) -> Dict[str, Any]:
    """Run a sandboxed simulation: do NOT modify DB state.

    - scenario: contains personnel overrides / removals / injected exceptions
    - start_date, days: horizon
    """
    # Build personnel list from scenario or default
    personnel = scenario.get("personnel")
    if personnel is None:
        # fallback small sample
        personnel = [
            {"employee_id": 1, "role_classification": "FOREMAN", "overtime_hours_30d": 0, "shutdown_certified": True},
            {"employee_id": 2, "role_classification": "PA_PANEL", "overtime_hours_30d": 5},
            {"employee_id": 3, "role_classification": "PA_PANEL", "overtime_hours_30d": 2},
            {"employee_id": 4, "role_classification": "PA_OUTSIDE", "overtime_hours_30d": 1},
            {"employee_id": 5, "role_classification": "PC", "overtime_hours_30d": 0},
            {"employee_id": 6, "role_classification": "PC", "overtime_hours_30d": 0},
            {"employee_id": 7, "role_classification": "PC", "overtime_hours_30d": 0},
            {"employee_id": 8, "role_classification": "PC", "overtime_hours_30d": 0},
        ]

    # run solver (in-memory)
    result = run_solver_demo(personnel, start_date, days=days)

    # score/risk placeholder
    risk = result.get("scores", {}).get("coverage_score", 0)

    # persist a copy to SIMULATION_PATH
    sim_dir = ensure_simulation_path()
    timestamp = datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
    fname = f"simulation_{timestamp}.json"
    out = {
        "created_at": timestamp,
        "scenario": scenario,
        "start_date": start_date.isoformat(),
        "days": days,
        "result": result,
        "risk_score": risk,
    }
    with open(sim_dir / fname, "w", encoding="utf-8") as fh:
        json.dump(out, fh, default=str, indent=2)

    return out
