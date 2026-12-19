from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://xsdtesting"


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"
        namespace = "http://xsdtesting"

    foo: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    bar: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
