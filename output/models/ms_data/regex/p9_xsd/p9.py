from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class MyEnum(StrEnum):
    VALUE_1 = "1"
    VALUE_2 = "2"
    VALUE_3 = "3"


@dataclass(kw_only=True)
class Regex:
    att: MyEnum | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[13])$",
        },
    )


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    elem: list[Regex] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_occurs": 1,
        },
    )
