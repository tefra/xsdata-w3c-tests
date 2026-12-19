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
            "name": "str00AẠ",
            "type": "Attribute",
        },
    )
    str10: str | None = field(
        default=None,
        metadata={
            "name": "str10-Ọ",
            "type": "Attribute",
        },
    )
    str20: str | None = field(
        default=None,
        metadata={
            "name": "str20ỹ",
            "type": "Attribute",
        },
    )
    str01_a: str | None = field(
        default=None,
        metadata={
            "name": "str01Aἀ",
            "type": "Attribute",
        },
    )
    str11: str | None = field(
        default=None,
        metadata={
            "name": "str11-Ἂ",
            "type": "Attribute",
        },
    )
    str21: str | None = field(
        default=None,
        metadata={
            "name": "str21ἕ",
            "type": "Attribute",
        },
    )
    str02_a: str | None = field(
        default=None,
        metadata={
            "name": "str02AἘ",
            "type": "Attribute",
        },
    )
    str12: str | None = field(
        default=None,
        metadata={
            "name": "str12-Ἒ",
            "type": "Attribute",
        },
    )
    str22: str | None = field(
        default=None,
        metadata={
            "name": "str22Ἕ",
            "type": "Attribute",
        },
    )
    str03_a: str | None = field(
        default=None,
        metadata={
            "name": "str03Aἠ",
            "type": "Attribute",
        },
    )
    str13: str | None = field(
        default=None,
        metadata={
            "name": "str13-ἲ",
            "type": "Attribute",
        },
    )
    str23: str | None = field(
        default=None,
        metadata={
            "name": "str23ὅ",
            "type": "Attribute",
        },
    )
    str04_a: str | None = field(
        default=None,
        metadata={
            "name": "str04AὈ",
            "type": "Attribute",
        },
    )
    str14: str | None = field(
        default=None,
        metadata={
            "name": "str14-Ὂ",
            "type": "Attribute",
        },
    )
    str24: str | None = field(
        default=None,
        metadata={
            "name": "str24Ὅ",
            "type": "Attribute",
        },
    )
    str05_a: str | None = field(
        default=None,
        metadata={
            "name": "str05Aὑ",
            "type": "Attribute",
        },
    )
    str06_a: str | None = field(
        default=None,
        metadata={
            "name": "str06Aὓ",
            "type": "Attribute",
        },
    )
    str07_a: str | None = field(
        default=None,
        metadata={
            "name": "str07Aὕ",
            "type": "Attribute",
        },
    )
    str08_a: str | None = field(
        default=None,
        metadata={
            "name": "str08Aὗ",
            "type": "Attribute",
        },
    )
    str09_a: str | None = field(
        default=None,
        metadata={
            "name": "str09AὙ",
            "type": "Attribute",
        },
    )
