from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

__NAMESPACE__ = "http://xsdtesting"


@dataclass(kw_only=True)
class Base:
    annotation: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )
    element_or_any: list[Base.Element | Base.AnyType] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "element",
                    "type": ForwardRef("Base.Element"),
                    "namespace": "",
                },
                {
                    "name": "any",
                    "type": ForwardRef("Base.AnyType"),
                    "namespace": "",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class Element:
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
    class AnyType:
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
class Derived(Base):
    pass


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"
        namespace = "http://xsdtesting"

    elem: Derived = field(
        metadata={
            "type": "Element",
            "namespace": "",
        }
    )
