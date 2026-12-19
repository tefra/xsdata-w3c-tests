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
            "name": "Ῠ00",
            "type": "Attribute",
        },
    )
    value_01: int | None = field(
        default=None,
        metadata={
            "name": "Ὺ01",
            "type": "Attribute",
        },
    )
    value_02: int | None = field(
        default=None,
        metadata={
            "name": "Ῥ02",
            "type": "Attribute",
        },
    )
    value_10: int | None = field(
        default=None,
        metadata={
            "name": "Ὸ10",
            "type": "Attribute",
        },
    )
    value_11: int | None = field(
        default=None,
        metadata={
            "name": "Ό11",
            "type": "Attribute",
        },
    )
    value_12: int | None = field(
        default=None,
        metadata={
            "name": "Ώ12",
            "type": "Attribute",
        },
    )
    value_20: int | None = field(
        default=None,
        metadata={
            "name": "ↀ20",
            "type": "Attribute",
        },
    )
    value_21: int | None = field(
        default=None,
        metadata={
            "name": "ↁ21",
            "type": "Attribute",
        },
    )
    value_22: int | None = field(
        default=None,
        metadata={
            "name": "ↂ22",
            "type": "Attribute",
        },
    )
    value_30: int | None = field(
        default=None,
        metadata={
            "name": "ぁ30",
            "type": "Attribute",
        },
    )
    value_31: int | None = field(
        default=None,
        metadata={
            "name": "な31",
            "type": "Attribute",
        },
    )
    value_32: int | None = field(
        default=None,
        metadata={
            "name": "ゔ32",
            "type": "Attribute",
        },
    )
    value_40: int | None = field(
        default=None,
        metadata={
            "name": "ァ40",
            "type": "Attribute",
        },
    )
    value_41: int | None = field(
        default=None,
        metadata={
            "name": "ネ41",
            "type": "Attribute",
        },
    )
    value_42: int | None = field(
        default=None,
        metadata={
            "name": "ヺ42",
            "type": "Attribute",
        },
    )
    value_50: int | None = field(
        default=None,
        metadata={
            "name": "ㄅ50",
            "type": "Attribute",
        },
    )
    value_51: int | None = field(
        default=None,
        metadata={
            "name": "ㄘ51",
            "type": "Attribute",
        },
    )
    value_52: int | None = field(
        default=None,
        metadata={
            "name": "ㄬ52",
            "type": "Attribute",
        },
    )
    value_60: int | None = field(
        default=None,
        metadata={
            "name": "가60",
            "type": "Attribute",
        },
    )
    value_61: int | None = field(
        default=None,
        metadata={
            "name": "쇑61",
            "type": "Attribute",
        },
    )
    value_62: int | None = field(
        default=None,
        metadata={
            "name": "힣62",
            "type": "Attribute",
        },
    )
