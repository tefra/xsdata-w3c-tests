from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-atomic-string-pattern-4-NS"


@dataclass(kw_only=True)
class NistschemaSvIvAtomicStringPattern4:
    class Meta:
        name = "NISTSchema-SV-IV-atomic-string-pattern-4"
        namespace = "NISTSchema-SV-IV-atomic-string-pattern-4-NS"

    value: str = field(
        metadata={
            "pattern": r"^(?:\d{1,5}[\t\n\r ]([A-Z][a-z]{1,20}[\t\n\r ]){4}Street\n([A-Z][a-z]{1,20}[\t\n\r ]){2},[\t\n\r ][A-Z]{2}[\t\n\r ]17687)$",
        }
    )
