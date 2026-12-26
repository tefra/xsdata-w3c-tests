from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "ElemDecl/annotation"


@dataclass(kw_only=True)
class Test:
    """
    This is an element declaration.
    """

    class Meta:
        namespace = "ElemDecl/annotation"


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "ElemDecl/annotation"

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
