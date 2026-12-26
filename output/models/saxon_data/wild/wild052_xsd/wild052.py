from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Zang:
    class Meta:
        name = "zang"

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


@dataclass(kw_only=True)
class Zing:
    class Meta:
        name = "zing"

    name: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    any_element: object | None = field(
        default=None,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "process_contents": "skip",
        },
    )
