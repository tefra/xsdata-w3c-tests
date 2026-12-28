from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef


@dataclass(kw_only=True)
class Node:
    class Meta:
        name = "node"

    node_or_id_or_idrefs: list[Node | Node.Id | Node.Idrefs] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "node",
                    "type": ForwardRef("Node"),
                },
                {
                    "name": "id",
                    "type": ForwardRef("Node.Id"),
                },
                {
                    "name": "idrefs",
                    "type": ForwardRef("Node.Idrefs"),
                },
            ),
        },
    )
    id_attribute: list[str | int] = field(
        default_factory=list,
        metadata={
            "name": "id",
            "type": "Attribute",
            "tokens": True,
            "id": True,
        },
    )
    idrefs_attribute: list[str | int] = field(
        default_factory=list,
        metadata={
            "name": "idrefs",
            "type": "Attribute",
            "tokens": True,
            "idref": True,
        },
    )

    @dataclass(kw_only=True)
    class Id:
        value: list[str | int] = field(
            default_factory=list,
            metadata={
                "tokens": True,
                "id": True,
            },
        )

    @dataclass(kw_only=True)
    class Idrefs:
        value: list[str | int] = field(
            default_factory=list,
            metadata={
                "tokens": True,
                "idref": True,
            },
        )


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    node: list[Node] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
        },
    )
