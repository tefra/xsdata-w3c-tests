from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Ids:
    class Meta:
        name = "ids"

    idref: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_occurs": 1,
            "idref": True,
        },
    )
    id1: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    id2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )


@dataclass(kw_only=True)
class Root(Ids):
    class Meta:
        name = "root"
