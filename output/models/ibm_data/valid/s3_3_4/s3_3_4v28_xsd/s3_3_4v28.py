from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Ids:
    class Meta:
        name = "ids"

    id_attr: str = field(
        default="zxc",
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    idref_attr: str = field(
        default="abc",
        metadata={
            "type": "Attribute",
            "idref": True,
        },
    )


@dataclass(kw_only=True)
class Root(Ids):
    class Meta:
        name = "root"
