from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://xsdtesting"


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"
        namespace = "http://xsdtesting"

    elem: Doc.Elem | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    ga1: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://xsdtesting",
        },
    )

    @dataclass(kw_only=True)
    class Elem:
        ga1: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://xsdtesting",
            },
        )
        ga2: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://xsdtesting",
            },
        )
