from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "AttrDecl/name"


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        namespace = "AttrDecl/name"

    a_a: int | None = field(
        default=None,
        metadata={
            "name": "Aƻa",
            "type": "Attribute",
        },
    )
    b_b: int | None = field(
        default=None,
        metadata={
            "name": "bƻB",
            "type": "Attribute",
        },
    )
