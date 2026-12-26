from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "AttrUse/attrDecl"


@dataclass(kw_only=True)
class ElementWithAttr:
    class Meta:
        name = "elementWithAttr"
        namespace = "AttrUse/attrDecl"

    number: int = field(
        metadata={
            "type": "Attribute",
            "namespace": "AttrUse/attrDecl",
        }
    )


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "AttrUse/attrDecl"

    any_element: object | None = field(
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
