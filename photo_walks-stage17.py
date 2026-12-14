# === Stage 17: Статусы записей ===
# Project: PhotoWalks
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Tuple


class WalkStatus(str, Enum):
    """Статусы жизненного цикла прогулки.

    Значения по умолчанию совпадают с типом str, чтобы их можно
    было удобно сравнивать с простыми строками из внешних источников.
    """

    DRAFT = "draft"
    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

    @classmethod
    def names(cls) -> Tuple[str, ...]:
        return tuple(status.value for status in cls)


@dataclass(frozen=True)
class Transition:
    """Разрешённый переход между двумя статусами.

    from_status и to_status хранятся как строки, чтобы таблица
    переходов была легко читаемой и сопоставимой с допустимыми
    именами статусов.
    """

    from_status: str
    to_status: str

    @property
    def key(self) -> Tuple[str, str]:
        return (self.from_status, self.to_status)


class LifecycleTable:
    """Таблица допустимых переходов между статусами.

    Хранит множество ключей {(откуда, куда)}. Метод is_allowed
    проверяет, что переход допустим, а метод transitions
    возвращает список всех разрешённых переходов.
    """

    def __init__(self, transitions: List[Transition] | None = None) -> None:
        self._allowed: set[Tuple[str, str]] = set()
        if transitions:
            for transition in transitions:
                self._allowed.add(transition.key)

    def add_transition(self, from_status: str, to_status: str) -> None:
        self._allowed.add((from_status, to_status))

    def is_allowed(self, from_status: str, to_status: str) -> bool:
        return (from_status, to_status) in self._allowed

    def transitions(self) -> List[Transition]:
        return [
            Transition(from_status, to_status)
            for from_status, to_status in sorted(self._allowed)
        ]


DEFAULT_TRANSITIONS: List[Transition] = [
    Transition(WalkStatus.DRAFT, WalkStatus.SCHEDULED),
    Transition(WalkStatus.SCHEDULED, WalkStatus.IN_PROGRESS),
    Transition(WalkStatus.IN_PROGRESS, WalkStatus.COMPLETED),
    Transition(WalkStatus.IN_PROGRESS, WalkStatus.CANCELLED),
    Transition(WalkStatus.SCHEDULED, WalkStatus.CANCELLED),
    Transition(WalkStatus.IN_PROGRESS, WalkStatus.SCHEDULED),
    Transition(WalkStatus.COMPLETED, WalkStatus.DRAFT),
    Transition(WalkStatus.CANCELLED, WalkStatus.DRAFT),
]

DEFAULT_LIFECYCLE = LifecycleTable(DEFAULT_TRANSITIONS)
