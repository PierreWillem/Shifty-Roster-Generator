# Placeholder for the CP-SAT model orchestrator

from app.solver.engine import IndustrialRosterEngine

# This module will provide higher-level entry points for creating full models,
# loading constraints, and invoking incremental solves.

def build_and_solve(personnel, days, previous=None, weights=None):
    engine = IndustrialRosterEngine(personnel=personnel, days=days, weights=weights, previous_assignments=previous)
    engine.add_single_shift_per_day_constraint()
    engine.add_coverage_constraints({"FOREMAN":1, "PA_PANEL":2, "PA_OUTSIDE":1, "PC":4})
    engine.add_fatigue_constraints()
    engine.build_objective()
    return engine.solve()
