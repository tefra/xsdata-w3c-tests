from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-list-time-pattern-5-NS"


@dataclass(kw_only=True)
class NistschemaSvIvListTimePattern5:
    class Meta:
        name = "NISTSchema-SV-IV-list-time-pattern-5"
        namespace = "NISTSchema-SV-IV-list-time-pattern-5-NS"

    value: list[str] = field(
        default_factory=list,
        metadata={
            "pattern": r"^(?:\d2:\d8:3\d 1\d:\d7:\d5 1\d:\d4:0\d \d3:\d9:4\d \d4:4\d:3\d)$",
            "tokens": True,
        },
    )
