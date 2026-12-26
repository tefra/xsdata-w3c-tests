from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class E:
    class Meta:
        name = "e"

    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
    any_attributes: dict[str, str] = field(
        default_factory=dict,
        metadata={
            "type": "Attributes",
            "namespace": "##any",
        },
    )
