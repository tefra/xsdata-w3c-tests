from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class CtA:
    class Meta:
        name = "ct-A"
        namespace = ""

    a1: bool = field(
        metadata={
            "type": "Element",
        }
    )
    a2: int = field(
        metadata={
            "type": "Element",
        }
    )


@dataclass(kw_only=True)
class E1(CtA):
    class Meta:
        name = "e1"
        namespace = ""
