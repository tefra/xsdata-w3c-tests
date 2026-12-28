from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "NISTSchema-SV-IV-atomic-string-pattern-5-NS"


@dataclass(kw_only=True)
class NistschemaSvIvAtomicStringPattern5:
    class Meta:
        name = "NISTSchema-SV-IV-atomic-string-pattern-5"
        namespace = "NISTSchema-SV-IV-atomic-string-pattern-5-NS"

    value: str = field(
        metadata={
            "pattern": r"^(?:\d{1,5}[\t\n\r ]([A-Z][a-z]{1,20}[\t\n\r ]){3}Street\n([A-Z][a-z]{1,20}[\t\n\r ]){1},[\t\n\r ][A-Z]{2}[\t\n\r ]11101)$",
        }
    )
