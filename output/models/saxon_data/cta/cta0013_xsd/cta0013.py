from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Chap:
    class Meta:
        name = "chap"

    value: str = field()
    de: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    lang: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fr: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class Part:
    class Meta:
        name = "part"

    chap: list[Chap] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
        },
    )
    lang: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    part: list[Part] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
        },
    )
    lang: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
