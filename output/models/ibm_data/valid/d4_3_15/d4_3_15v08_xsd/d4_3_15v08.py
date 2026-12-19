from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class ComType:
    class Meta:
        name = "comType"

    value: int = field()
    attr: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Root(ComType):
    class Meta:
        name = "root"
