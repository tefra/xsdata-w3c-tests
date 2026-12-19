from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://xsdtesting"


@dataclass(kw_only=True)
class AttRef:
    class Meta:
        name = "attRef"

    aga1: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    aga2: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"
        namespace = "http://xsdtesting"

    elem: AttRef | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
