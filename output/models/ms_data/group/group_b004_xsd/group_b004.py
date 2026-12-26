from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef


@dataclass(kw_only=True)
class ComplexType:
    class Meta:
        name = "complexType"

    r1_or_r2_or_r3: list[ComplexType.R1 | ComplexType.R2 | ComplexType.R3] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "r1",
                        "type": ForwardRef("ComplexType.R1"),
                        "namespace": "",
                        "max_occurs": 2,
                    },
                    {
                        "name": "r2",
                        "type": ForwardRef("ComplexType.R2"),
                        "namespace": "",
                        "max_occurs": 4,
                    },
                    {
                        "name": "r3",
                        "type": ForwardRef("ComplexType.R3"),
                        "namespace": "",
                        "max_occurs": 2,
                    },
                ),
                "max_occurs": 8,
            },
        )
    )

    @dataclass(kw_only=True)
    class R1:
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
    class R2:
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
    class R3:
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
class Elem(ComplexType):
    class Meta:
        name = "elem"


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    elem: Elem = field(
        metadata={
            "type": "Element",
        }
    )
