from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class DiceTerm:
    quantity: int
    faces: int
    sign: int = 1


@dataclass(slots=True)
class DiceExpression:
    dice_terms: list[DiceTerm] = field(default_factory=list)
    modifier: int = 0

    @property
    def has_dice(self) -> bool:
        return bool(self.dice_terms)


@dataclass(slots=True)
class RepeatedRollRequest:
    repetitions: int
    expression: DiceExpression


@dataclass(slots=True)
class DiceTermResult:
    quantity: int
    faces: int
    sign: int
    rolls: list[int]
    subtotal: int


@dataclass(slots=True)
class DiceRollResult:
    terms: list[DiceTermResult]
    modifier: int
    total: int


@dataclass(slots=True)
class RepeatedRollGroupResult:
    index: int
    result: DiceRollResult


@dataclass(slots=True)
class RepeatedRollResult:
    expression: DiceExpression
    repetitions: int
    groups: list[RepeatedRollGroupResult]
    best_total: int


@dataclass(slots=True)
class DualityRollResult:
    hope_die_faces: int
    hope_roll: int
    fear_roll: int
    base_total: int
    extras: DiceRollResult | None
    modifier: int
    total: int
    outcome: str
