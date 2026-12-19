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
            "name": "ᄋ00",
            "type": "Attribute",
        },
    )
    value_01: int | None = field(
        default=None,
        metadata={
            "name": "ᄋ01",
            "type": "Attribute",
        },
    )
    value_02: int | None = field(
        default=None,
        metadata={
            "name": "ᄌ02",
            "type": "Attribute",
        },
    )
    value_10: int | None = field(
        default=None,
        metadata={
            "name": "ᄎ10",
            "type": "Attribute",
        },
    )
    value_11: int | None = field(
        default=None,
        metadata={
            "name": "ᄐ11",
            "type": "Attribute",
        },
    )
    value_12: int | None = field(
        default=None,
        metadata={
            "name": "ᄒ12",
            "type": "Attribute",
        },
    )
    value_20: int | None = field(
        default=None,
        metadata={
            "name": "ᄼ20",
            "type": "Attribute",
        },
    )
    value_30: int | None = field(
        default=None,
        metadata={
            "name": "ᄾ30",
            "type": "Attribute",
        },
    )
    value_40: int | None = field(
        default=None,
        metadata={
            "name": "ᅀ40",
            "type": "Attribute",
        },
    )
    value_50: int | None = field(
        default=None,
        metadata={
            "name": "ᅌ50",
            "type": "Attribute",
        },
    )
    value_60: int | None = field(
        default=None,
        metadata={
            "name": "ᅎ60",
            "type": "Attribute",
        },
    )
    value_70: int | None = field(
        default=None,
        metadata={
            "name": "ᅐ70",
            "type": "Attribute",
        },
    )
    value_80: int | None = field(
        default=None,
        metadata={
            "name": "ᅔ80",
            "type": "Attribute",
        },
    )
    value_81: int | None = field(
        default=None,
        metadata={
            "name": "ᅔ81",
            "type": "Attribute",
        },
    )
    value_82: int | None = field(
        default=None,
        metadata={
            "name": "ᅕ82",
            "type": "Attribute",
        },
    )
    value_90: int | None = field(
        default=None,
        metadata={
            "name": "ᅙ90",
            "type": "Attribute",
        },
    )
