from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "ST_final"


@dataclass(kw_only=True)
class Test:
    class Meta:
        name = "test"
        namespace = "ST_final"

    value: str = field(
        metadata={
            "pattern": r"^(?:1|2|3|4)$",
        }
    )
