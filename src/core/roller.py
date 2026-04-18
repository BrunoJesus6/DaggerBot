from __future__ import annotations

import random

from .models import (
    DiceExpression,
    DiceRollResult,
    DiceTerm,
    DiceTermResult,
    RepeatedRollGroupResult,
    RepeatedRollRequest,
    RepeatedRollResult,
)


def roll_die(faces: int) -> int:
    return random.randint(1, faces)


def roll_term(term: DiceTerm) -> DiceTermResult:
    rolls = [roll_die(term.faces) for _ in range(term.quantity)]
    subtotal = sum(rolls) * term.sign
    return DiceTermResult(
        quantity=term.quantity,
        faces=term.faces,
        sign=term.sign,
        rolls=rolls,
        subtotal=subtotal,
    )


def roll_expression(expression: DiceExpression) -> DiceRollResult:
    results = [roll_term(term) for term in expression.dice_terms]
    total = sum(term.subtotal for term in results) + expression.modifier
    return DiceRollResult(terms=results, modifier=expression.modifier, total=total)


def roll_repeated_expression(request: RepeatedRollRequest) -> RepeatedRollResult:
    groups: list[RepeatedRollGroupResult] = []

    for index in range(1, request.repetitions + 1):
        result = roll_expression(request.expression)
        groups.append(
            RepeatedRollGroupResult(
                index=index,
                result=result,
            )
        )

    best_total = max(group.result.total for group in groups)
    return RepeatedRollResult(
        expression=request.expression,
        repetitions=request.repetitions,
        groups=groups,
        best_total=best_total,
    )
