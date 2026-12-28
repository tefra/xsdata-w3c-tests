from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-list-gYear-pattern-1-NS"


@dataclass(kw_only=True)
class NistschemaSvIvListGYearPattern1:
    class Meta:
        name = "NISTSchema-SV-IV-list-gYear-pattern-1"
        namespace = "NISTSchema-SV-IV-list-gYear-pattern-1-NS"

    value: list[str] = field(
        default_factory=list,
        metadata={
            "pattern": r"^(?:\d\d81 \d\d41 18\d\d \d\d64 19\d\d \d\d72 \d\d38 \d\d27)$",
            "tokens": True,
        },
    )
