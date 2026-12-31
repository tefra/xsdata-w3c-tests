from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

__NAMESPACE__ = "a"


@dataclass(kw_only=True)
class C:
    class Meta:
        name = "c"

    any_element_or_x_or_y: list[C.X | C.Y | object] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "x",
                    "type": ForwardRef("C.X"),
                    "namespace": "",
                },
                {
                    "name": "y",
                    "type": ForwardRef("C.Y"),
                    "namespace": "",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##any",
                },
            ),
            "min_occurs": 2,
        },
    )

    @dataclass(kw_only=True)
    class X:
        value: int = field()

    @dataclass(kw_only=True)
    class Y:
        value: int = field()


@dataclass(kw_only=True)
class D:
    class Meta:
        name = "d"

    x: int = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    y: int = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    any_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "a"

    p: D = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
    any_element: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
        },
    )
