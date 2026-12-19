from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "AttrDecl/name"


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "AttrDecl/name"

    value_00: int | None = field(
        default=None,
        metadata={
            "name": "ງ00",
            "type": "Attribute",
        },
    )
    value_01: int | None = field(
        default=None,
        metadata={
            "name": "ງ01",
            "type": "Attribute",
        },
    )
    value_02: int | None = field(
        default=None,
        metadata={
            "name": "ຈ02",
            "type": "Attribute",
        },
    )
    value_10: int | None = field(
        default=None,
        metadata={
            "name": "ຊ10",
            "type": "Attribute",
        },
    )
    value_20: int | None = field(
        default=None,
        metadata={
            "name": "ຍ20",
            "type": "Attribute",
        },
    )
    value_30: int | None = field(
        default=None,
        metadata={
            "name": "ດ30",
            "type": "Attribute",
        },
    )
    value_31: int | None = field(
        default=None,
        metadata={
            "name": "ຕ31",
            "type": "Attribute",
        },
    )
    value_32: int | None = field(
        default=None,
        metadata={
            "name": "ທ32",
            "type": "Attribute",
        },
    )
    value_40: int | None = field(
        default=None,
        metadata={
            "name": "ນ40",
            "type": "Attribute",
        },
    )
    value_41: int | None = field(
        default=None,
        metadata={
            "name": "ຜ41",
            "type": "Attribute",
        },
    )
    value_42: int | None = field(
        default=None,
        metadata={
            "name": "ຟ42",
            "type": "Attribute",
        },
    )
    value_50: int | None = field(
        default=None,
        metadata={
            "name": "ມ50",
            "type": "Attribute",
        },
    )
    value_51: int | None = field(
        default=None,
        metadata={
            "name": "ຢ51",
            "type": "Attribute",
        },
    )
    value_52: int | None = field(
        default=None,
        metadata={
            "name": "ຣ52",
            "type": "Attribute",
        },
    )
    value_60: int | None = field(
        default=None,
        metadata={
            "name": "ລ60",
            "type": "Attribute",
        },
    )
    value_70: int | None = field(
        default=None,
        metadata={
            "name": "ວ70",
            "type": "Attribute",
        },
    )
    value_80: int | None = field(
        default=None,
        metadata={
            "name": "ສ80",
            "type": "Attribute",
        },
    )
    value_81: int | None = field(
        default=None,
        metadata={
            "name": "ສ81",
            "type": "Attribute",
        },
    )
    value_82: int | None = field(
        default=None,
        metadata={
            "name": "ຫ82",
            "type": "Attribute",
        },
    )
    value_90: int | None = field(
        default=None,
        metadata={
            "name": "ອ90",
            "type": "Attribute",
        },
    )
    value_91: int | None = field(
        default=None,
        metadata={
            "name": "ອ91",
            "type": "Attribute",
        },
    )
    value_92: int | None = field(
        default=None,
        metadata={
            "name": "ຮ92",
            "type": "Attribute",
        },
    )
