from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Test:
    class Meta:
        name = "test"

    complex_att: str | None = field(
        default=None,
        metadata={
            "name": "complexAtt",
            "type": "Attribute",
        },
    )
    global_att: int | None = field(
        default=None,
        metadata={
            "name": "globalAtt",
            "type": "Attribute",
        },
    )
    item1: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    item2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
