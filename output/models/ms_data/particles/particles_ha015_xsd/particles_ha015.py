from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

__NAMESPACE__ = "http://xsdtesting"


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"
        namespace = "http://xsdtesting"

    foo_or_bar: Doc.Foo | Doc.Bar | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "foo",
                    "type": ForwardRef("Doc.Foo"),
                },
                {
                    "name": "bar",
                    "type": ForwardRef("Doc.Bar"),
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class Foo:
        content: object | None = field(
            default=None,
            metadata={
                "type": "Wildcard",
            },
        )

    @dataclass(kw_only=True)
    class Bar:
        content: object | None = field(
            default=None,
            metadata={
                "type": "Wildcard",
            },
        )
