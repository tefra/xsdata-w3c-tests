from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Idrefs:
    class Meta:
        name = "idrefs"

    idref_subelement: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_occurs": 1,
            "idref": True,
        },
    )
    idref1: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "idref": True,
        },
    )
    idref2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "idref": True,
        },
    )


@dataclass(kw_only=True)
class Ids:
    class Meta:
        name = "ids"

    idref_element: list[Idrefs] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_occurs": 1,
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
