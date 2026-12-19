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
            "name": "str00AῨ",
            "type": "Attribute",
        },
    )
    str10: str | None = field(
        default=None,
        metadata={
            "name": "str10-Ὺ",
            "type": "Attribute",
        },
    )
    str20: str | None = field(
        default=None,
        metadata={
            "name": "str20Ῥ",
            "type": "Attribute",
        },
    )
    str01_a: str | None = field(
        default=None,
        metadata={
            "name": "str01AῸ",
            "type": "Attribute",
        },
    )
    str11: str | None = field(
        default=None,
        metadata={
            "name": "str11-Ό",
            "type": "Attribute",
        },
    )
    str21: str | None = field(
        default=None,
        metadata={
            "name": "str21Ώ",
            "type": "Attribute",
        },
    )
    str02_a: str | None = field(
        default=None,
        metadata={
            "name": "str02Aↀ",
            "type": "Attribute",
        },
    )
    str12: str | None = field(
        default=None,
        metadata={
            "name": "str12-ↁ",
            "type": "Attribute",
        },
    )
    str22: str | None = field(
        default=None,
        metadata={
            "name": "str22ↂ",
            "type": "Attribute",
        },
    )
    str03_a: str | None = field(
        default=None,
        metadata={
            "name": "str03Aぁ",
            "type": "Attribute",
        },
    )
    str13: str | None = field(
        default=None,
        metadata={
            "name": "str13-な",
            "type": "Attribute",
        },
    )
    str23: str | None = field(
        default=None,
        metadata={
            "name": "str23ゔ",
            "type": "Attribute",
        },
    )
    str04_a: str | None = field(
        default=None,
        metadata={
            "name": "str04Aァ",
            "type": "Attribute",
        },
    )
    str14: str | None = field(
        default=None,
        metadata={
            "name": "str14-ネ",
            "type": "Attribute",
        },
    )
    str24: str | None = field(
        default=None,
        metadata={
            "name": "str24ヺ",
            "type": "Attribute",
        },
    )
    str05_a: str | None = field(
        default=None,
        metadata={
            "name": "str05Aㄅ",
            "type": "Attribute",
        },
    )
    str15: str | None = field(
        default=None,
        metadata={
            "name": "str15-ㄘ",
            "type": "Attribute",
        },
    )
    str25: str | None = field(
        default=None,
        metadata={
            "name": "str25ㄬ",
            "type": "Attribute",
        },
    )
    str06_a: str | None = field(
        default=None,
        metadata={
            "name": "str06A가",
            "type": "Attribute",
        },
    )
    str16: str | None = field(
        default=None,
        metadata={
            "name": "str16-쇑",
            "type": "Attribute",
        },
    )
    str26: str | None = field(
        default=None,
        metadata={
            "name": "str26힣",
            "type": "Attribute",
        },
    )
