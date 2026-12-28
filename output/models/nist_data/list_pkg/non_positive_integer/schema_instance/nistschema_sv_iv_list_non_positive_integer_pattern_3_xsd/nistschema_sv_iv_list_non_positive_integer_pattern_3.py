from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-list-nonPositiveInteger-pattern-3-NS"


@dataclass(kw_only=True)
class NistschemaSvIvListNonPositiveIntegerPattern3:
    class Meta:
        name = "NISTSchema-SV-IV-list-nonPositiveInteger-pattern-3"
        namespace = "NISTSchema-SV-IV-list-nonPositiveInteger-pattern-3-NS"

    value: list[str] = field(
        default_factory=list,
        metadata={
            "pattern": r"^(?:\-\d{1} \-\d{5} \-\d{9} \-\d{13} \-\d{18})$",
            "tokens": True,
        },
    )
