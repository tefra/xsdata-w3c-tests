from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class ComplexType:
    class Meta:
        name = "complexType"

    x: object | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "",
        },
    )


@dataclass(kw_only=True)
class Elem(ComplexType):
    class Meta:
        name = "elem"

    group_elem: object | None = field(
        default=None,
        metadata={
            "name": "groupElem",
            "type": "Element",
            "namespace": "",
        },
    )
    att2: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    att3: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    elem: Elem = field(
        metadata={
            "type": "Element",
        }
    )
