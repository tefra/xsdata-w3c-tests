from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class AttRef:
    class Meta:
        name = "attRef"

    att1: object = field(
        metadata={
            "type": "Attribute",
        }
    )
    att2: object = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    elem: AttRef | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    foo: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
