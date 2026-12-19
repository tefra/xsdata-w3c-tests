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
            "name": "str00Aᅟ",
            "type": "Attribute",
        },
    )
    str10: str | None = field(
        default=None,
        metadata={
            "name": "str10-ᅠ",
            "type": "Attribute",
        },
    )
    str20: str | None = field(
        default=None,
        metadata={
            "name": "str20ᅡ",
            "type": "Attribute",
        },
    )
    str01_a: str | None = field(
        default=None,
        metadata={
            "name": "str01Aᅣ",
            "type": "Attribute",
        },
    )
    str02_a: str | None = field(
        default=None,
        metadata={
            "name": "str02Aᅥ",
            "type": "Attribute",
        },
    )
    str03_a: str | None = field(
        default=None,
        metadata={
            "name": "str03Aᅧ",
            "type": "Attribute",
        },
    )
    str04_a: str | None = field(
        default=None,
        metadata={
            "name": "str04Aᅩ",
            "type": "Attribute",
        },
    )
    str05_a: str | None = field(
        default=None,
        metadata={
            "name": "str05Aᅭ",
            "type": "Attribute",
        },
    )
    str15: str | None = field(
        default=None,
        metadata={
            "name": "str15-ᅭ",
            "type": "Attribute",
        },
    )
    str25: str | None = field(
        default=None,
        metadata={
            "name": "str25ᅮ",
            "type": "Attribute",
        },
    )
    str06_a: str | None = field(
        default=None,
        metadata={
            "name": "str06Aᅲ",
            "type": "Attribute",
        },
    )
    str16: str | None = field(
        default=None,
        metadata={
            "name": "str16-ᅲ",
            "type": "Attribute",
        },
    )
    str26: str | None = field(
        default=None,
        metadata={
            "name": "str26ᅳ",
            "type": "Attribute",
        },
    )
    str07_a: str | None = field(
        default=None,
        metadata={
            "name": "str07Aᅵ",
            "type": "Attribute",
        },
    )
    str08_a: str | None = field(
        default=None,
        metadata={
            "name": "str08Aᆞ",
            "type": "Attribute",
        },
    )
    str09_a: str | None = field(
        default=None,
        metadata={
            "name": "str09Aᆨ",
            "type": "Attribute",
        },
    )
