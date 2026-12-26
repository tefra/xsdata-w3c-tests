from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "ElemDecl/scope"


@dataclass(kw_only=True)
class Global:
    class Meta:
        namespace = "ElemDecl/scope"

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
        namespace = "ElemDecl/scope"

    global_value: Global = field(
        metadata={
            "name": "Global",
            "type": "Element",
        }
    )
    local: object | None = field(
        default=None,
        metadata={
            "name": "Local",
            "type": "Element",
            "namespace": "",
        },
    )
