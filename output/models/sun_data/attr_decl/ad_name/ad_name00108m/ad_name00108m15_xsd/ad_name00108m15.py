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
            "name": "str00Aະ",
            "type": "Attribute",
        },
    )
    str01_a: str | None = field(
        default=None,
        metadata={
            "name": "str01Aາ",
            "type": "Attribute",
        },
    )
    str11: str | None = field(
        default=None,
        metadata={
            "name": "str11-າ",
            "type": "Attribute",
        },
    )
    str21: str | None = field(
        default=None,
        metadata={
            "name": "str21ຳ",
            "type": "Attribute",
        },
    )
    str02_a: str | None = field(
        default=None,
        metadata={
            "name": "str02Aຽ",
            "type": "Attribute",
        },
    )
    str03_a: str | None = field(
        default=None,
        metadata={
            "name": "str03Aເ",
            "type": "Attribute",
        },
    )
    str13: str | None = field(
        default=None,
        metadata={
            "name": "str13-ໂ",
            "type": "Attribute",
        },
    )
    str23: str | None = field(
        default=None,
        metadata={
            "name": "str23ໄ",
            "type": "Attribute",
        },
    )
    str04_a: str | None = field(
        default=None,
        metadata={
            "name": "str04Aཀ",
            "type": "Attribute",
        },
    )
    str14: str | None = field(
        default=None,
        metadata={
            "name": "str14-གྷ",
            "type": "Attribute",
        },
    )
    str24: str | None = field(
        default=None,
        metadata={
            "name": "str24ཇ",
            "type": "Attribute",
        },
    )
    str05_a: str | None = field(
        default=None,
        metadata={
            "name": "str05Aཉ",
            "type": "Attribute",
        },
    )
    str15: str | None = field(
        default=None,
        metadata={
            "name": "str15-ཙ",
            "type": "Attribute",
        },
    )
    str25: str | None = field(
        default=None,
        metadata={
            "name": "str25ཀྵ",
            "type": "Attribute",
        },
    )
    str06_a: str | None = field(
        default=None,
        metadata={
            "name": "str06Aᄀ",
            "type": "Attribute",
        },
    )
    str07_a: str | None = field(
        default=None,
        metadata={
            "name": "str07Aᄂ",
            "type": "Attribute",
        },
    )
    str17: str | None = field(
        default=None,
        metadata={
            "name": "str17-ᄂ",
            "type": "Attribute",
        },
    )
    str27: str | None = field(
        default=None,
        metadata={
            "name": "str27ᄃ",
            "type": "Attribute",
        },
    )
    str08_a: str | None = field(
        default=None,
        metadata={
            "name": "str08Aᄅ",
            "type": "Attribute",
        },
    )
    str18: str | None = field(
        default=None,
        metadata={
            "name": "str18-ᄆ",
            "type": "Attribute",
        },
    )
    str28: str | None = field(
        default=None,
        metadata={
            "name": "str28ᄇ",
            "type": "Attribute",
        },
    )
    str09_a: str | None = field(
        default=None,
        metadata={
            "name": "str09Aᄉ",
            "type": "Attribute",
        },
    )
