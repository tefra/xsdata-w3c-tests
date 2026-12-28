from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Ids:
    class Meta:
        name = "ids"

    idref_element: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
            "idref": True,
        }
    )
    id_attr: str = field(
        default="zxc",
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )


@dataclass(kw_only=True)
class Root(Ids):
    class Meta:
        name = "root"
