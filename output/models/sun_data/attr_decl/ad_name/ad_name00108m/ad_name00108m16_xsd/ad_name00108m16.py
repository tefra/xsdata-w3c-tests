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
            "name": "str00Aᄋ",
            "type": "Attribute",
        },
    )
    str10: str | None = field(
        default=None,
        metadata={
            "name": "str10-ᄋ",
            "type": "Attribute",
        },
    )
    str20: str | None = field(
        default=None,
        metadata={
            "name": "str20ᄌ",
            "type": "Attribute",
        },
    )
    str01_a: str | None = field(
        default=None,
        metadata={
            "name": "str01Aᄎ",
            "type": "Attribute",
        },
    )
    str11: str | None = field(
        default=None,
        metadata={
            "name": "str11-ᄐ",
            "type": "Attribute",
        },
    )
    str21: str | None = field(
        default=None,
        metadata={
            "name": "str21ᄒ",
            "type": "Attribute",
        },
    )
    str02_a: str | None = field(
        default=None,
        metadata={
            "name": "str02Aᄼ",
            "type": "Attribute",
        },
    )
    str03_a: str | None = field(
        default=None,
        metadata={
            "name": "str03Aᄾ",
            "type": "Attribute",
        },
    )
    str04_a: str | None = field(
        default=None,
        metadata={
            "name": "str04Aᅀ",
            "type": "Attribute",
        },
    )
    str05_a: str | None = field(
        default=None,
        metadata={
            "name": "str05Aᅌ",
            "type": "Attribute",
        },
    )
    str06_a: str | None = field(
        default=None,
        metadata={
            "name": "str06Aᅎ",
            "type": "Attribute",
        },
    )
    str07_a: str | None = field(
        default=None,
        metadata={
            "name": "str07Aᅐ",
            "type": "Attribute",
        },
    )
    str08_a: str | None = field(
        default=None,
        metadata={
            "name": "str08Aᅔ",
            "type": "Attribute",
        },
    )
    str18: str | None = field(
        default=None,
        metadata={
            "name": "str18-ᅔ",
            "type": "Attribute",
        },
    )
    str28: str | None = field(
        default=None,
        metadata={
            "name": "str28ᅕ",
            "type": "Attribute",
        },
    )
    str09_a: str | None = field(
        default=None,
        metadata={
            "name": "str09Aᅙ",
            "type": "Attribute",
        },
    )
