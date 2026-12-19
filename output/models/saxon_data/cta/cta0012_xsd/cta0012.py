from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Chap:
    class Meta:
        name = "chap"

    de: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    fr: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    en: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    chap: list[Chap] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
        },
    )
    lang: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
