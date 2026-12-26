from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "ElemDecl/maxOccurs"


@dataclass(kw_only=True)
class Local:
    class Meta:
        namespace = "ElemDecl/maxOccurs"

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


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "ElemDecl/maxOccurs"

    local: Local = field(
        metadata={
            "name": "Local",
            "type": "Element",
        }
    )
