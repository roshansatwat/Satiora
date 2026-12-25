"""Meal plan from confirmed items and macro targets.

Planned approach: ask the AI for a plan that uses the items first, then check the
result in plain Python (macros within 10% of target, no ingredient that breaks the
user's dietary needs) and regenerate if the check fails. The AI call itself should
sit behind the same kind of small wrapper as `vision.py`.
"""
from .schemas import PlanRequest

MACRO_TOLERANCE = 0.10


def within_tolerance(actual: float, target: float, tolerance: float = MACRO_TOLERANCE) -> bool:
    return target > 0 and abs(actual - target) / target <= tolerance


def build_plan(request: PlanRequest) -> dict:
    """TODO: generate, verify and return the plan."""
    raise NotImplementedError
