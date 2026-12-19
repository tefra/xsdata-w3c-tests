from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal


@dataclass(kw_only=True)
class Root:
    class Meta:
        name = "root"
        nillable = True

    value: Decimal | None = field(
        metadata={
            "nillable": True,
        }
    )
    nil: str = field(
        init=False,
        default="true",
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/2001/XMLSchema-instance",
        },
    )
