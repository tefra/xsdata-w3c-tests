from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

__NAMESPACE__ = "http://xsdtesting"


@dataclass(kw_only=True)
class Foo:
    class Meta:
        name = "foo"

    f1_or_f2: list[Foo.F1 | Foo.F2] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "f1",
                    "type": ForwardRef("Foo.F1"),
                    "namespace": "http://xsdtesting",
                    "max_occurs": 5,
                },
                {
                    "name": "f2",
                    "type": ForwardRef("Foo.F2"),
                    "namespace": "http://xsdtesting",
                },
            ),
            "min_occurs": 1,
            "max_occurs": 5,
        },
    )

    @dataclass(kw_only=True)
    class F1:
        content: object | None = field(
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
    class F2:
        content: object | None = field(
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
class B:
    c1_or_c2: Foo | object = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "c1",
                    "type": Foo,
                    "namespace": "http://xsdtesting",
                },
                {
                    "name": "c2",
                    "type": object,
                    "namespace": "http://xsdtesting",
                },
            ),
        }
    )


@dataclass(kw_only=True)
class Bar(Foo):
    class Meta:
        name = "bar"


@dataclass(kw_only=True)
class R(B):
    pass


@dataclass(kw_only=True)
class Elem(R):
    class Meta:
        name = "elem"
        namespace = "http://xsdtesting"


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"
        namespace = "http://xsdtesting"

    elem: Elem = field(
        metadata={
            "type": "Element",
        }
    )
