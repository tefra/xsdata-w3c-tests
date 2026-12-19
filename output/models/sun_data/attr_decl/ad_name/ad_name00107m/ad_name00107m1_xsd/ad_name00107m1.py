from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "AttrDecl/name"


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "AttrDecl/name"

    number00: int | None = field(
        default=None,
        metadata={
            "name": "number00一",
            "type": "Attribute",
        },
    )
    number10: int | None = field(
        default=None,
        metadata={
            "name": "number10盒",
            "type": "Attribute",
        },
    )
    number20: int | None = field(
        default=None,
        metadata={
            "name": "number20龥",
            "type": "Attribute",
        },
    )
    number01: int | None = field(
        default=None,
        metadata={
            "name": "number01〇",
            "type": "Attribute",
        },
    )
    number02: int | None = field(
        default=None,
        metadata={
            "name": "number02〡",
            "type": "Attribute",
        },
    )
    number12: int | None = field(
        default=None,
        metadata={
            "name": "number12〥",
            "type": "Attribute",
        },
    )
    number22: int | None = field(
        default=None,
        metadata={
            "name": "number22〩",
            "type": "Attribute",
        },
    )
