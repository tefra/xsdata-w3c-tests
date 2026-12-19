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
            "name": "Ὓ00",
            "type": "Attribute",
        },
    )
    value_10: int | None = field(
        default=None,
        metadata={
            "name": "Ὕ10",
            "type": "Attribute",
        },
    )
    value_20: int | None = field(
        default=None,
        metadata={
            "name": "Ὗ20",
            "type": "Attribute",
        },
    )
    value_21: int | None = field(
        default=None,
        metadata={
            "name": "Ὦ21",
            "type": "Attribute",
        },
    )
    value_22: int | None = field(
        default=None,
        metadata={
            "name": "ώ22",
            "type": "Attribute",
        },
    )
    value_30: int | None = field(
        default=None,
        metadata={
            "name": "ᾰ30",
            "type": "Attribute",
        },
    )
    value_31: int | None = field(
        default=None,
        metadata={
            "name": "ᾰ31",
            "type": "Attribute",
        },
    )
    value_32: int | None = field(
        default=None,
        metadata={
            "name": "ᾱ32",
            "type": "Attribute",
        },
    )
    value_40: int | None = field(
        default=None,
        metadata={
            "name": "Ᾰ40",
            "type": "Attribute",
        },
    )
    value_41: int | None = field(
        default=None,
        metadata={
            "name": "Ᾱ41",
            "type": "Attribute",
        },
    )
    value_42: int | None = field(
        default=None,
        metadata={
            "name": "Ά42",
            "type": "Attribute",
        },
    )
    value_50: int | None = field(
        default=None,
        metadata={
            "name": "Ὲ50",
            "type": "Attribute",
        },
    )
    value_51: int | None = field(
        default=None,
        metadata={
            "name": "Έ51",
            "type": "Attribute",
        },
    )
    value_52: int | None = field(
        default=None,
        metadata={
            "name": "Ή52",
            "type": "Attribute",
        },
    )
    value_60: int | None = field(
        default=None,
        metadata={
            "name": "ῐ60",
            "type": "Attribute",
        },
    )
    value_61: int | None = field(
        default=None,
        metadata={
            "name": "ῐ61",
            "type": "Attribute",
        },
    )
    value_62: int | None = field(
        default=None,
        metadata={
            "name": "ῑ62",
            "type": "Attribute",
        },
    )
    value_70: int | None = field(
        default=None,
        metadata={
            "name": "Ῐ70",
            "type": "Attribute",
        },
    )
    value_71: int | None = field(
        default=None,
        metadata={
            "name": "Ῑ71",
            "type": "Attribute",
        },
    )
    value_72: int | None = field(
        default=None,
        metadata={
            "name": "Ί72",
            "type": "Attribute",
        },
    )
    value_80: int | None = field(
        default=None,
        metadata={
            "name": "ῠ80",
            "type": "Attribute",
        },
    )
    value_81: int | None = field(
        default=None,
        metadata={
            "name": "ῠ81",
            "type": "Attribute",
        },
    )
    value_82: int | None = field(
        default=None,
        metadata={
            "name": "ῡ82",
            "type": "Attribute",
        },
    )
    value_90: int | None = field(
        default=None,
        metadata={
            "name": "ῥ90",
            "type": "Attribute",
        },
    )
