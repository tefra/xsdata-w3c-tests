from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "ElemDecl/name"


@dataclass(kw_only=True)
class Global:
    class Meta:
        namespace = "ElemDecl/name"

    local: bool = field(
        init=False,
        default=True,
        metadata={
            "name": "Local",
            "type": "Element",
            "namespace": "",
        },
    )


@dataclass(kw_only=True)
class Main:
    class Meta:
        namespace = "ElemDecl/name"

    value: bool = field()


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "ElemDecl/name"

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
