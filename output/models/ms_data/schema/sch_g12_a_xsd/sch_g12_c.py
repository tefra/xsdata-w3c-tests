from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "ns-b"


@dataclass(kw_only=True)
class FooC:
    class Meta:
        name = "foo_c"
        namespace = "ns-b"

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
