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
            "name": "ᆫ00",
            "type": "Attribute",
        },
    )
    value_10: int | None = field(
        default=None,
        metadata={
            "name": "ᆮ10",
            "type": "Attribute",
        },
    )
    value_11: int | None = field(
        default=None,
        metadata={
            "name": "ᆮ11",
            "type": "Attribute",
        },
    )
    value_12: int | None = field(
        default=None,
        metadata={
            "name": "ᆯ12",
            "type": "Attribute",
        },
    )
    value_20: int | None = field(
        default=None,
        metadata={
            "name": "ᆷ20",
            "type": "Attribute",
        },
    )
    value_21: int | None = field(
        default=None,
        metadata={
            "name": "ᆷ21",
            "type": "Attribute",
        },
    )
    value_22: int | None = field(
        default=None,
        metadata={
            "name": "ᆸ22",
            "type": "Attribute",
        },
    )
    value_30: int | None = field(
        default=None,
        metadata={
            "name": "ᆺ30",
            "type": "Attribute",
        },
    )
    value_40: int | None = field(
        default=None,
        metadata={
            "name": "ᆼ40",
            "type": "Attribute",
        },
    )
    value_41: int | None = field(
        default=None,
        metadata={
            "name": "ᆿ41",
            "type": "Attribute",
        },
    )
    value_42: int | None = field(
        default=None,
        metadata={
            "name": "ᇂ42",
            "type": "Attribute",
        },
    )
    value_50: int | None = field(
        default=None,
        metadata={
            "name": "ᇫ50",
            "type": "Attribute",
        },
    )
    value_60: int | None = field(
        default=None,
        metadata={
            "name": "ᇰ60",
            "type": "Attribute",
        },
    )
    value_70: int | None = field(
        default=None,
        metadata={
            "name": "ᇹ70",
            "type": "Attribute",
        },
    )
    value_80: int | None = field(
        default=None,
        metadata={
            "name": "Ḁ80",
            "type": "Attribute",
        },
    )
    value_81: int | None = field(
        default=None,
        metadata={
            "name": "Ṋ81",
            "type": "Attribute",
        },
    )
    value_82: int | None = field(
        default=None,
        metadata={
            "name": "ẕ82",
            "type": "Attribute",
        },
    )
    value_90: int | None = field(
        default=None,
        metadata={
            "name": "ẛ90",
            "type": "Attribute",
        },
    )
