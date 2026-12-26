from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://xsdtesting"


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"
        namespace = "http://xsdtesting"

    a1: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    a2: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    a5: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    a4: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    a3: object | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )


@dataclass(kw_only=True)
class Foo:
    class Meta:
        name = "foo"
        namespace = "http://xsdtesting"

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
