from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-list-integer-pattern-2-NS"


@dataclass(kw_only=True)
class NistschemaSvIvListIntegerPattern2:
    class Meta:
        name = "NISTSchema-SV-IV-list-integer-pattern-2"
        namespace = "NISTSchema-SV-IV-list-integer-pattern-2-NS"

    value: list[str] = field(
        default_factory=list,
        metadata={
            "pattern": r"^(?:\-\d{18} \-\d{10} \-\d{4} \d{1} \d{7} \d{18})$",
            "tokens": True,
        },
    )
