from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class UidPid(StrEnum):
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"


@dataclass(kw_only=True)
class Uid:
    class Meta:
        name = "uid"

    pid: list[int | UidPid] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_occurs": 1,
            "min_inclusive": 8,
            "max_inclusive": 72,
        },
    )
    val: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    val2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"

    uid: list[Uid] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
        },
    )
