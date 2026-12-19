from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Global:
    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
