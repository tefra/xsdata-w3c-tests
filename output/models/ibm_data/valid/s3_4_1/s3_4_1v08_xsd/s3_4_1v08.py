from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

__NAMESPACE__ = "a"


@dataclass(kw_only=True)
class C:
    class Meta:
        name = "c"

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
class D:
    class Meta:
        name = "d"

    choice: list[D.X | D.Y | D.Z | object] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "x",
                    "type": ForwardRef("D.X"),
                    "namespace": "",
                },
                {
                    "name": "y",
                    "type": ForwardRef("D.Y"),
                    "namespace": "",
                },
                {
                    "name": "z",
                    "type": ForwardRef("D.Z"),
                    "namespace": "",
                },
                {
                    "wildcard": True,
                    "type": object,
                    "namespace": "##any",
                },
            ),
            "min_occurs": 3,
        },
    )

    @dataclass(kw_only=True)
    class X:
        value: int = field()

    @dataclass(kw_only=True)
    class Y:
        value: int = field()

    @dataclass(kw_only=True)
    class Z:
        value: int = field()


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
