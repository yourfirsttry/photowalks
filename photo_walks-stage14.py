# === Stage 14: Слияние записей ===
# Project: PhotoWalks
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class TimeOfDay(Enum):
    MORNING = "morning"
    NOON = "noon"
    EVENING = "evening"


class District(Enum):
    CITY_CENTER = "city_center"
    PARK = "park"
    RIVER = "river"


@dataclass
class Walk:
    name: str
    district: District
    time_of_day: TimeOfDay
    duration: int


def _pick(field: str) -> str:
    raise NotImplementedError


def _pick_enum(enum_cls: type, values: list[str]) -> Any:
    return enum_cls(values[0])


def _pick_str(values: list[str]) -> str:
    return values[0]


def _pick_duration(values: list[int]) -> int:
    return values[0]


def merge_walks(first: Walk, second: Walk, *, name: str | None = None) -> Walk:
    return Walk(
        name=name or first.name,
        district=_pick_enum(District, [first.district.value, second.district.value]),
        time_of_day=_pick_enum(
            TimeOfDay, [first.time_of_day.value, second.time_of_day.value]
        ),
        duration=_pick_duration([first.duration, second.duration]),
    )


def merge_walks_by_strategy(
    first: Walk,
    second: Walk,
    *,
    name: str | None = None,
    district: str | None = None,
    time_of_day: str | None = None,
    duration: int | None = None,
) -> Walk:
    choices = {
        "name": name,
        "district": district,
        "time_of_day": time_of_day,
        "duration": duration,
    }
    return Walk(
        name=name or first.name,
        district=District(district or first.district.value),
        time_of_day=TimeOfDay(time_of_day or first.time_of_day.value),
        duration=duration if duration is not None else first.duration,
    )


def merge_walks_by_index(first: Walk, second: Walk, *, index: int) -> Walk:
    return Walk(
        name=first.name if index == 0 else second.name,
        district=first.district if index == 0 else second.district,
        time_of_day=first.time_of_day if index == 0 else second.time_of_day,
        duration=first.duration if index == 0 else second.duration,
    )


def merge_all_walks(walks: list[Walk], *, name: str | None = None) -> Walk:
    if not walks:
        raise ValueError("no walks to merge")
    return _reduce(walks, merge_walks, name=name)


def _reduce(items: list[Any], combine: Any, *, name: str | None = None) -> Any:
    result = items[0]
    for other in items[1:]:
        result = combine(result, other, name=name)
    return result
