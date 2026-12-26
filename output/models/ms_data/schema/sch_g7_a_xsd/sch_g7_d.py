from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "ns-d"


@dataclass(kw_only=True)
class CtA:
    class Meta:
        name = "ct-A"

    a1: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    a2: str = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )


@dataclass(kw_only=True)
class Foo:
    class Meta:
        name = "foo"
        namespace = "ns-d"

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
class E1(CtA):
    class Meta:
        name = "e1"
        namespace = "ns-d"
