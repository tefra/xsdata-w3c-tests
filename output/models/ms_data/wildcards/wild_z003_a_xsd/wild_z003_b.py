from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "urn:bar"


@dataclass(kw_only=True)
class Ct:
    class Meta:
        name = "ct"

    a: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )


@dataclass(kw_only=True)
class Elem:
    class Meta:
        name = "elem"
        namespace = "urn:bar"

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
