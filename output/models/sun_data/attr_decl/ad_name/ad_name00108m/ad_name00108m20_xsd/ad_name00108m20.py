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
            "name": "str00AὛ",
            "type": "Attribute",
        },
    )
    str01_a: str | None = field(
        default=None,
        metadata={
            "name": "str01AὝ",
            "type": "Attribute",
        },
    )
    str02_a: str | None = field(
        default=None,
        metadata={
            "name": "str02AὟ",
            "type": "Attribute",
        },
    )
    str12: str | None = field(
        default=None,
        metadata={
            "name": "str12-Ὦ",
            "type": "Attribute",
        },
    )
    str22: str | None = field(
        default=None,
        metadata={
            "name": "str22ώ",
            "type": "Attribute",
        },
    )
    str03_a: str | None = field(
        default=None,
        metadata={
            "name": "str03Aᾰ",
            "type": "Attribute",
        },
    )
    str13: str | None = field(
        default=None,
        metadata={
            "name": "str13-ᾰ",
            "type": "Attribute",
        },
    )
    str23: str | None = field(
        default=None,
        metadata={
            "name": "str23ᾱ",
            "type": "Attribute",
        },
    )
    str04_a: str | None = field(
        default=None,
        metadata={
            "name": "str04AᾸ",
            "type": "Attribute",
        },
    )
    str14: str | None = field(
        default=None,
        metadata={
            "name": "str14-Ᾱ",
            "type": "Attribute",
        },
    )
    str24: str | None = field(
        default=None,
        metadata={
            "name": "str24Ά",
            "type": "Attribute",
        },
    )
    str05_a: str | None = field(
        default=None,
        metadata={
            "name": "str05AῈ",
            "type": "Attribute",
        },
    )
    str15: str | None = field(
        default=None,
        metadata={
            "name": "str15-Έ",
            "type": "Attribute",
        },
    )
    str25: str | None = field(
        default=None,
        metadata={
            "name": "str25Ή",
            "type": "Attribute",
        },
    )
    str06_a: str | None = field(
        default=None,
        metadata={
            "name": "str06Aῐ",
            "type": "Attribute",
        },
    )
    str16: str | None = field(
        default=None,
        metadata={
            "name": "str16-ῐ",
            "type": "Attribute",
        },
    )
    str26: str | None = field(
        default=None,
        metadata={
            "name": "str26ῑ",
            "type": "Attribute",
        },
    )
    str07_a: str | None = field(
        default=None,
        metadata={
            "name": "str07AῘ",
            "type": "Attribute",
        },
    )
    str17: str | None = field(
        default=None,
        metadata={
            "name": "str17-Ῑ",
            "type": "Attribute",
        },
    )
    str27: str | None = field(
        default=None,
        metadata={
            "name": "str27Ί",
            "type": "Attribute",
        },
    )
    str08_a: str | None = field(
        default=None,
        metadata={
            "name": "str08Aῠ",
            "type": "Attribute",
        },
    )
    str18: str | None = field(
        default=None,
        metadata={
            "name": "str18-ῠ",
            "type": "Attribute",
        },
    )
    str28: str | None = field(
        default=None,
        metadata={
            "name": "str28ῡ",
            "type": "Attribute",
        },
    )
    str09_a: str | None = field(
        default=None,
        metadata={
            "name": "str09Aῥ",
            "type": "Attribute",
        },
    )
