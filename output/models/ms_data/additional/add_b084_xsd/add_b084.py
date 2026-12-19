from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    elem: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
