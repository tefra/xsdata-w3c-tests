from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Doc:
    class Meta:
        name = "doc"

    elem: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "",
            "min_occurs": 1,
            "pattern": r"^(?:[ \xa0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000]*)$",
        },
    )
