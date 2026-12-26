from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef


@dataclass(kw_only=True)
class Foo:
    class Meta:
        name = "foo"

    e1: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    e2: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    f1: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    f2: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    c1_or_c2: Foo.C1 | Foo.C2 = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "c1",
                    "type": ForwardRef("Foo.C1"),
                    "namespace": "",
                },
                {
                    "name": "c2",
                    "type": ForwardRef("Foo.C2"),
                    "namespace": "",
                },
            ),
        }
    )
    d1_or_d2: Foo.D1 | Foo.D2 = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "d1",
                    "type": ForwardRef("Foo.D1"),
                    "namespace": "",
                },
                {
                    "name": "d2",
                    "type": ForwardRef("Foo.D2"),
                    "namespace": "",
                },
            ),
        }
    )

    @dataclass(kw_only=True)
    class C1:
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
    class C2:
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
    class D1:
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
    class D2:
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
class Doc(Foo):
    class Meta:
        name = "doc"
