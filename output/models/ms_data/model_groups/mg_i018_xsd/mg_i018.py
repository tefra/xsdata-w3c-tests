from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef


@dataclass(kw_only=True)
class Foo:
    class Meta:
        name = "foo"

    choice: Foo.S1 | Foo.S2 | Foo.S3 | Foo.S4 | object | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "s1",
                    "type": ForwardRef("Foo.S1"),
                    "namespace": "",
                },
                {
                    "name": "s2",
                    "type": ForwardRef("Foo.S2"),
                    "namespace": "",
                },
                {
                    "name": "s3",
                    "type": ForwardRef("Foo.S3"),
                    "namespace": "",
                },
                {
                    "name": "s4",
                    "type": ForwardRef("Foo.S4"),
                    "namespace": "",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "http://n1 http://n2 http://n3 http://n4",
                    "max_occurs": 4,
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class S1:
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
    class S2:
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
    class S3:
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
    class S4:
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
