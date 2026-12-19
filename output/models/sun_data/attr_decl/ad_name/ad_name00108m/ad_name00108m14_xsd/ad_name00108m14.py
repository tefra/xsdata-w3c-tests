from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "AttrDecl/name"


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "AttrDecl/name"

    str00_a: str | None = field(
        default=None,
        metadata={
            "name": "str00Aງ",
            "type": "Attribute",
        },
    )
    str10: str | None = field(
        default=None,
        metadata={
            "name": "str10-ງ",
            "type": "Attribute",
        },
    )
    str20: str | None = field(
        default=None,
        metadata={
            "name": "str20ຈ",
            "type": "Attribute",
        },
    )
    str01_a: str | None = field(
        default=None,
        metadata={
            "name": "str01Aຊ",
            "type": "Attribute",
        },
    )
    str02_a: str | None = field(
        default=None,
        metadata={
            "name": "str02Aຍ",
            "type": "Attribute",
        },
    )
    str03_a: str | None = field(
        default=None,
        metadata={
            "name": "str03Aດ",
            "type": "Attribute",
        },
    )
    str13: str | None = field(
        default=None,
        metadata={
            "name": "str13-ຕ",
            "type": "Attribute",
        },
    )
    str23: str | None = field(
        default=None,
        metadata={
            "name": "str23ທ",
            "type": "Attribute",
        },
    )
    str04_a: str | None = field(
        default=None,
        metadata={
            "name": "str04Aນ",
            "type": "Attribute",
        },
    )
    str14: str | None = field(
        default=None,
        metadata={
            "name": "str14-ຜ",
            "type": "Attribute",
        },
    )
    str24: str | None = field(
        default=None,
        metadata={
            "name": "str24ຟ",
            "type": "Attribute",
        },
    )
    str05_a: str | None = field(
        default=None,
        metadata={
            "name": "str05Aມ",
            "type": "Attribute",
        },
    )
    str15: str | None = field(
        default=None,
        metadata={
            "name": "str15-ຢ",
            "type": "Attribute",
        },
    )
    str25: str | None = field(
        default=None,
        metadata={
            "name": "str25ຣ",
            "type": "Attribute",
        },
    )
    str06_a: str | None = field(
        default=None,
        metadata={
            "name": "str06Aລ",
            "type": "Attribute",
        },
    )
    str07_a: str | None = field(
        default=None,
        metadata={
            "name": "str07Aວ",
            "type": "Attribute",
        },
    )
    str08_a: str | None = field(
        default=None,
        metadata={
            "name": "str08Aສ",
            "type": "Attribute",
        },
    )
    str18: str | None = field(
        default=None,
        metadata={
            "name": "str18-ສ",
            "type": "Attribute",
        },
    )
    str28: str | None = field(
        default=None,
        metadata={
            "name": "str28ຫ",
            "type": "Attribute",
        },
    )
    str09_a: str | None = field(
        default=None,
        metadata={
            "name": "str09Aອ",
            "type": "Attribute",
        },
    )
    str19: str | None = field(
        default=None,
        metadata={
            "name": "str19-ອ",
            "type": "Attribute",
        },
    )
    str29: str | None = field(
        default=None,
        metadata={
            "name": "str29ຮ",
            "type": "Attribute",
        },
    )
