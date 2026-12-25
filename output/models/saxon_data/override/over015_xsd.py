from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from xml.etree.ElementTree import QName


class NotaFooBar(Enum):
    FOO = QName("foo")
    BAR = QName("bar")
    BEZ = QName("bez")


@dataclass(kw_only=True)
class StructuredDate:
    class Meta:
        name = "structuredDate"

    year: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    month: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    day: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    nota: NotaFooBar | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    para_or_bezzle: list[StructuredDate | NotaFooBar] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "para",
                    "type": StructuredDate,
                },
                {
                    "name": "bezzle",
                    "type": NotaFooBar,
                },
            ),
            "min_occurs": 1,
        },
    )
