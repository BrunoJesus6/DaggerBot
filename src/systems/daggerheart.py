from __future__ import annotations

from src.core.models import DiceExpression, DualityRollResult
from src.core.roller import roll_die, roll_expression


def resolve_duality_outcome(hope_roll: int, fear_roll: int) -> str:
    if hope_roll > fear_roll:
        return "Esperança"
    if fear_roll > hope_roll:
        return "Medo"
    return "Crítico"


def roll_duality(hope_die_faces: int = 12, expression: DiceExpression | None = None) -> DualityRollResult:
    fear_roll = roll_die(12)
    hope_roll = roll_die(hope_die_faces)
    base_total = hope_roll + fear_roll

    extras_result = roll_expression(expression) if expression and expression.has_dice else None
    modifier = expression.modifier if expression else 0
    extras_total = sum(term.subtotal for term in extras_result.terms) if extras_result else 0

    total = base_total + extras_total + modifier
    outcome = resolve_duality_outcome(hope_roll, fear_roll)

    return DualityRollResult(
        hope_die_faces=hope_die_faces,
        hope_roll=hope_roll,
        fear_roll=fear_roll,
        base_total=base_total,
        extras=extras_result,
        modifier=modifier,
        total=total,
        outcome=outcome,
    )
