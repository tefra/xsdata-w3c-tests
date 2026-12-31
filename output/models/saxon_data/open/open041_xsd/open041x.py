from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Beta:
    class Meta:
        name = "beta"

    open_com_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "http://open.com/",
        },
    )
