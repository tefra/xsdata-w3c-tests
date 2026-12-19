from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"
        nillable = True

    value: str | None = field(
        default="abc",
        metadata={
            "nillable": True,
        },
    )
