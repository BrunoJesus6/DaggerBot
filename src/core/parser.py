from __future__ import annotations

import re
from dataclasses import dataclass

from .models import DiceExpression, DiceTerm, RepeatedRollRequest

_TOKEN_PATTERN = re.compile(r"([+-])([^+-]+)")
_MAX_EXPRESSION_LENGTH = 200
_MAX_DICE_QUANTITY = 100
_MAX_DIE_FACES = 1000
_MAX_REPETITIONS = 20


@dataclass(slots=True)
class DualityInput:
    hope_die_faces: int = 12
    expression: DiceExpression | None = None


def parse_dice_expression(text: str) -> DiceExpression | None:
    cleaned = text.lower().replace(" ", "")
    if not cleaned or len(cleaned) > _MAX_EXPRESSION_LENGTH:
        return None

    if cleaned[0] not in "+-":
        cleaned = "+" + cleaned

    tokens = _TOKEN_PATTERN.findall(cleaned)
    if not tokens:
        return None

    dice_terms: list[DiceTerm] = []
    modifier = 0

    for sign_text, raw_value in tokens:
        sign = -1 if sign_text == "-" else 1

        if "d" in raw_value:
            parts = raw_value.split("d", 1)
            if len(parts) != 2:
                return None

            quantity_text, faces_text = parts
            if not quantity_text.isdigit() or not faces_text.isdigit():
                return None

            quantity = int(quantity_text)
            faces = int(faces_text)

            if not (1 <= quantity <= _MAX_DICE_QUANTITY):
                return None
            if not (2 <= faces <= _MAX_DIE_FACES):
                return None

            dice_terms.append(DiceTerm(quantity=quantity, faces=faces, sign=sign))
        else:
            if not raw_value.isdigit():
                return None
            modifier += sign * int(raw_value)

    return DiceExpression(dice_terms=dice_terms, modifier=modifier)


def parse_duality_args(args: tuple[str, ...]) -> DualityInput | None:
    hope_die_faces = 12
    expression_parts: list[str] = []

    for arg in args:
        normalized = arg.lower().strip()
        if not normalized:
            continue

        if normalized.startswith("d") and normalized[1:].isdigit():
            faces = int(normalized[1:])
            if faces < 2 or faces > _MAX_DIE_FACES:
                return None
            hope_die_faces = faces
            continue

        expression_parts.append(arg)

    expression: DiceExpression | None = None
    if expression_parts:
        expression = parse_dice_expression(" ".join(expression_parts))
        if expression is None:
            return None

    return DualityInput(hope_die_faces=hope_die_faces, expression=expression)


def parse_repeated_roll(text: str) -> RepeatedRollRequest | None:
    cleaned = text.lower().replace(" ", "")
    if cleaned.count("#") != 1:
        return None

    repetitions_text, expression_text = cleaned.split("#", 1)
    if not repetitions_text.isdigit() or not expression_text:
        return None

    repetitions = int(repetitions_text)
    if not (1 <= repetitions <= _MAX_REPETITIONS):
        return None

    expression = parse_dice_expression(expression_text)
    if expression is None or not expression.has_dice:
        return None

    return RepeatedRollRequest(repetitions=repetitions, expression=expression)
