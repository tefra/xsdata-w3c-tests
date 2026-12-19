from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    foo: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_length": 6,
        },
    )
    att: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_length": 6,
        },
    )
