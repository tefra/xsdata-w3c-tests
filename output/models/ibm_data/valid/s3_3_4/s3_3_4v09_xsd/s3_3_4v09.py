from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


@dataclass(kw_only=True)
class Ids:
    class Meta:
        name = "ids"

    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )


class ValueConstraint(StrEnum):
    ASD = "asd"


@dataclass(kw_only=True)
class Idrefs:
    class Meta:
        name = "idrefs"

    idref: ValueConstraint = field(
        init=False,
        default=ValueConstraint.ASD,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"

    a: Ids = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    b: Idrefs = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
