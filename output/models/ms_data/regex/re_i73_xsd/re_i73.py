from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    elem: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_occurs": 1,
            "pattern": r"^(?:(\t|[\t\n\r ])a(\r\n|\r|\n|[\t\n\r ])+([\t\n\r ]|\t)b([\t\n\r ]|\r\n|\r|\n)*)$",
        },
    )
